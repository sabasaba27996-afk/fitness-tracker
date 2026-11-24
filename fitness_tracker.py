import json, os
class Workout:
   def __init__(self, name, minutes, calories):
    if not name.strip() or minutes <= 0 or calories < 0:
     raise ValueError("Enter a name, minutes > 0 and calories >= 0")
    self.name = name.strip().title()
    self.minutes = int(minutes)
    self.calories = int(calories)

   def to_dict(self):
    return {"Workout": self.name, "Minutes": self.minutes, "Calories": self.calories}
   def show(self):
    print(f"{self.name} | {self.minutes} min | {self.calories} cal")

class FitnessTracker:
  def __init__(self):
   self.workouts = []
  def add_workout(self, workout):
   self.workouts.append(workout)
  def summary(self):
    mins = sum(w.minutes for w in self.workouts)
    cals = sum(w.calories for w in self.workouts)
    return {"count": len(self.workouts), "minutes": mins, "calories": cals}
  def save(self, file):
    try:
        os.makedirs(os.path.dirname(file), exist_ok=True)
        with open(file, "w") as f:
           json.dump([w.to_dict() for w in self.workouts], f, indent=2)
    except IOError:
       print("Could not save the file.")
  def load(self, file):
    try:
       with open(file, "r") as f:
            data = json.load(f)
       self.workouts = [Workout(d["Workout"], d["Minutes"], d["Calories"])
                       for d in data]
    except FileNotFoundError:
     self.workouts = [] # first run, no file yet
    except (json.JSONDecodeError, KeyError, ValueError):
     print("File data is corrupted.")