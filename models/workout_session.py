from datetime import datetime


class WorkoutSession:

    def __init__(self, exercise_name, date=None):
        self.exercise = exercise_name
        self.sets = []
        self.date = date or datetime.now()

    def add_set(self, reps):
        set_data = {
            "set_no": len(self.sets) + 1,
            "reps": reps,
            "time": datetime.now()
        }

        self.sets.append(set_data)

        return set_data

    def count_sets(self):
        return len(self.sets)

    def total_reps(self):
        return sum(s["reps"] for s in self.sets)

    def last_rest(self):

        if len(self.sets) < 2:
            return None

        t1 = self.sets[-2]["time"]
        t2 = self.sets[-1]["time"]

        return (t2 - t1).seconds