# Personal Fitness Tracker
A Python mini project to log workouts and track total minutes and calories.
Built with Object-Oriented Programming, file handling and exception handling,
with a Streamlit web interface.
## Features
- Add workouts (name, minutes, calories)
- View a summary: workout count, total minutes, total calories
- Data saved to data/workouts.json and reloaded on start
- Input validation and error handling
## Project Structure
- fitness_tracker.py : Workout and FitnessTracker classes
- app.py : Streamlit web app
- requirements.txt : dependencies
- data/workouts.json : saved data (created automatically)
## Run Locally
pip install -r requirements.txt
streamlit run app.py
## Tech Stack
Python, Streamlit, JSON
## Live Demo
Add your Streamlit link here.