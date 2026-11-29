import streamlit as st
from fitness_tracker import Workout, FitnessTracker

st.set_page_config(page_title="FitTrack | Personal Fitness Tracker", page_icon="🏃🏻‍♀️", layout="wide")

st.markdown("""
    <style>

    /* Main page background */
    .stApp {
        background-color: #F7F3FF;
    }

    /* Main FitTrack heading */
    h1 {
        color: #6A0DAD;
        font-weight: 800;
    }

    /* Personal Fitness Tracker subtitle */
    h3 {
        color: #8B5CF6;
        font-weight: 600;
    }

    /* Form styling */
    .stForm {
        background-color: #FFFFFF;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #E9D5FF;
        box-shadow: 0 4px 15px rgba(106, 13, 173, 0.08);
    }

    /* Dashboard metric cards */
    .stMetric {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #E9D5FF;
        box-shadow: 0 3px 12px rgba(106, 13, 173, 0.08);
    }
   /* Workout history table */
[data-testid="stDataFrame"] {
    border: 1px solid #E9D5FF;
    border-radius: 15px;
    box-shadow: 0 3px 12px rgba(106, 13, 173, 0.08);
    overflow: hidden;
}
)

    </style>
""", unsafe_allow_html=True)


FILE = "data/workouts.json"
tracker = FitnessTracker()
tracker.load(FILE)
st.title("🏃🏻‍♀️ FitTrack")

st.markdown("#### Your Personal Fitness Tracker")
st.caption("Track your workouts, monitor your progress," " and stay consistent with your fitness goals.")
st.divider()

st.header("➕ Add a Workout")    
with st.form("add_form", clear_on_submit=True):
   name = st.text_input("Workout name")
   minutes = st.number_input("Minutes", min_value=1, value=30)
   calories = st.number_input("Calories burned", min_value=0, value=200)
   if st.form_submit_button("Add workout"):
         try:
                        tracker.add_workout(Workout(name, minutes, calories))
                        tracker.save(FILE)
                        st.success("Workout added!")
         except ValueError as e:
                        st.error(str(e))
         try:
            tracker.add_workout(Workout(name, minutes, calories))
            tracker.save(FILE)
            st.success("Workout added!")
         except ValueError as e:
          st.error(str(e))
s = tracker.summary()

st.header("📊 Your Activity Summary")

c1, c2, c3 = st.columns(3)
with c1:
     st.metric("Total Workouts", s["count"], delta=f"{s['count']} workouts")
with c2:
     st.metric("Exercise Minutes", s["minutes"], delta=f"{s['minutes']} minutes")
with c3:
     st.metric("Calories Burned", s["calories"], delta=f"{s['calories']} calories")
st.divider()

if tracker.workouts:

    st.header("📋 Workout History")
    st.dataframe(
        [w.to_dict() for w in tracker.workouts],
        use_container_width=True,
        hide_index=True,
        column_config=
        {
            "Workout": st.column_config.TextColumn
            (
                  
                "Workout",
                alignment="center"
            ),
            "Minutes": st.column_config.NumberColumn
            (
                "Minutes",
                format="%d min",
                alignment="center"
            ),
            "Calories": st.column_config.NumberColumn
            (
                "Calories",
                format="%d cal",
                alignment="center"
            )
        }
    )