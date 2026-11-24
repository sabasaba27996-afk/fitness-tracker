import streamlit as st
from fitness_tracker import Workout, FitnessTracker

FILE = "data/workouts.json"
tracker = FitnessTracker()
tracker.load(FILE)
st.title("Personal Fitness Tracker")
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
s = tracker.summary()
c1, c2, c3 = st.columns(3)
c1.metric("Workouts", s["count"])
c2.metric("Total minutes", s["minutes"])
c3.metric("Total calories", s["calories"])

if tracker.workouts:
 st.dataframe([w.to_dict() for w in tracker.workouts], use_container_width=True)