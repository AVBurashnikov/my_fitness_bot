class ExerciseService:

    def __init__(self, storage):
        self.storage = storage

    def list_exercises(self):
        return self.storage.exercises

    def add_exercise(self, name):

        name = name.title()

        if name in self.storage.exercises:
            return False

        self.storage.exercises.append(name)

        return True