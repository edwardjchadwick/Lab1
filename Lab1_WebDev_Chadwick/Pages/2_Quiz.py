import streamlit as st


# SINGLES BADMINTON QUIZ (Playstyle + Gear)


st.set_page_config(page_title="Singles Badminton Quiz", page_icon="🏸", layout="centered")

st.title("🏸 Singles Badminton Playstyle + Gear Quiz")

st.image("images/singles_banner.png", caption="Singles = movement, patience, and placement.")
st.image("images/footwork.jpg", caption="Footwork is most important.")

st.write("Answer the questions, then click **Get my result** to see your singles archetype + gear tips.")

# Singles archetype scores
score_attacker = 0
score_rally = 0
score_tactician = 0
score_counter = 0

st.divider()

q1 = st.radio(  #NEW
    "1) In singles, how do you usually win points?",
    [
        "I create a chance then smash/kill",
        "I outlast them in long rallies",
        "I move them around with placement/deception",
        "I soak pressure then counter at the right moment"
    ]
)
if q1 == "I create a chance then smash/kill":
    score_attacker += 3
elif q1 == "I outlast them in long rallies":
    score_rally += 3
elif q1 == "I move them around with placement/deception":
    score_tactician += 3
else:
    score_counter += 3

# Q2: Shot identity (multiselect)
q2 = st.multiselect(  #NEW
    "2) Which shots are your *signature* in singles? (Pick 1–3)",
    ["Steep smash", "Fast drop", "Slice drop", "Tight net shot", "Punch clear", "High clear", "Defensive lift", "Drive/flat push"]
)
if "Steep smash" in q2:
    score_attacker += 2
if "Fast drop" in q2:
    score_attacker += 1
    score_tactician += 1
if "Slice drop" in q2:
    score_tactician += 2
if "Tight net shot" in q2:
    score_tactician += 2
    score_counter += 1
if "Punch clear" in q2:
    score_counter += 1
    score_tactician += 1
if "High clear" in q2:
    score_rally += 2
if "Defensive lift" in q2:
    score_rally += 2
    score_counter += 1
if "Drive/flat push" in q2:
    score_counter += 2

# Q3: Risk level (slider)
q3 = st.slider(  #NEW
    "3) How risky do you play in singles?",
    1, 10, 5
)
if q3 >= 8:
    score_attacker += 2
elif q3 <= 3:
    score_rally += 1
    score_counter += 1
else:
    score_tactician += 1

# Q4: Your most common “loss reason” (selectbox)
q4 = st.selectbox(
    "4) When you lose a singles match, it’s usually because…",
    [
        "I can’t finish chances (missed kills / weak attack)",
        "I get tired or my legs fade",
        "I make too many unforced errors",
        "I get rushed and can’t handle pressure",
        "My opponent reads me too easily"
    ]
)
if q4 == "I can’t finish chances (missed kills / weak attack)":
    score_attacker += 2
elif q4 == "I get tired or my legs fade":
    score_rally += 2
elif q4 == "I make too many unforced errors":
    score_tactician += 1
    score_rally += 1
elif q4 == "I get rushed and can’t handle pressure":
    score_counter += 2
else:
    score_tactician += 2

# Q5: Footwork + conditioning preference (radio)
q5 = st.radio(
    "5) Which training feels most like it would help you?",
    [
        "Explosive power (jumps, smash speed)",
        "Endurance + consistency (long drills, repeats)",
        "Net + control drills (tightness, deception)",
        "Defense-to-attack transitions (blocks into counters)"
    ]
)
if q5 == "Explosive power (jumps, smash speed)":
    score_attacker += 2
elif q5 == "Endurance + consistency (long drills, repeats)":
    score_rally += 2
elif q5 == "Net + control drills (tightness, deception)":
    score_tactician += 2
else:
    score_counter += 2

# Q6: How often you break strings
q6 = st.number_input(  #NEW
    "6) About how many times have you broken strings in the last 3 months?",
    min_value=0, max_value=30, value=0
)
breaks_a_lot = (q6 >= 3)

st.divider()



if st.button("🏸 Get my result!"):
    scores = {
        "Aggressive Finisher (Singles Attacker)": score_attacker,
        "Endurance Retriever (Rally Builder)": score_rally,
        "Placement Tactician (Control Player)": score_tactician,
        "Counter-Puncher (Absorb & Strike)": score_counter
    }
    best = max(scores, key=scores.get)

    st.subheader(f"Your singles archetype: **{best}**")

    # Results + Gear recommendations
    if "Aggressive" in best:
        st.write("### What this means")
        st.write("- You’re trying to **create openings** and end rallies with steep attacks.")
        st.write("### Gear suggestions (singles)")
        st.write("- **Racket balance:** slightly head-heavy (more punch on clears/smashes).")
        st.write("- **Shaft:** medium-stiff to stiff (best if your swing is fast).")
        st.write("- **Strings:** repulsion or control strings; avoid super-thin if you break a lot.")
        st.write("- **Tension:** mid range (power + control).")
        st.image("images/attacker_singles.jpg", caption="Lin Dan, the GOAT")

    elif "Endurance" in best:
        st.write("### What this means")
        st.write("- You win by **retrieving everything**, staying calm, and forcing errors.")
        st.write("### Gear suggestions (singles)")
        st.write("- **Racket balance:** even or head-light (speed + defense).")
        st.write("- **Shaft:** medium (easier length on clears when tired).")
        st.write("- **Strings:** slightly thicker for durability + bigger sweet spot.")
        st.write("- **Shoes:** cushioning + stability (your legs are your weapon).")
        st.image("images/rally_singles.jpg", caption="Kodai Naraoka, current world rank 10")

    elif "Placement" in best:
        st.write("### What this means")
        st.write("- You control rallies with **tempo, angles, and deception**.")
        st.write("### Gear suggestions (singles)")
        st.write("- **Racket balance:** even balance (best all-around touch).")
        st.write("- **Shaft:** medium-stiff (crisper response on net + pushes).")
        st.write("- **Strings:** thinner gauge can give sharper bite if you don’t break often.")
        st.write("- **Tension:** a bit higher if your contact is consistent (more precision).")
        st.image("images/tactician_singles.jpg", caption="Kento Momota, biggest 'what if' in badminton")

    else:  # Counter-Puncher
        st.write("### What this means")
        st.write("- You handle pressure well and flip defense into offense with **timed counters**.")
        st.write("### Gear suggestions (singles)")
        st.write("- **Racket balance:** head-light to even (quick reactions + counter drives).")
        st.write("- **Shaft:** medium-stiff (fast response without feeling dead).")
        st.write("- **Strings:** durable + responsive (you’ll block/counter a lot).")
        st.write("- **Tension:** mid (helps both defense and quick counters).")
        st.image("images/counterattacker_singles.jpg", caption="Chen Long, greatest counter attacker to ever live")

    if breaks_a_lot:
        st.info("Durability tip: since you break strings often, avoid super-thin strings and consider a slightly lower tension for longer life.")

    st.write("### Score breakdown")
    st.write(scores)

    st.balloons()  #NEW

