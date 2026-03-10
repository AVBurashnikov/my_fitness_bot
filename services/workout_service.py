from models.workout_session import WorkoutSession


class WorkoutService:

    def __init__(self, storage):
        self.storage = storage

    def start_session(self, user_id, exercise):
        session = WorkoutSession(exercise)
        self.storage.set_session(user_id, session)
        return session

    def get_session(self, user_id):
        return self.storage.get_session(user_id)

    def record_set(self, user_id, reps):
        session = self.get_session(user_id)
        if not session:
            return None
        session.add_set(reps)
        return session

    def finish_session(self, user_id):
        session = self.get_session(user_id)
        self.storage.clear_session(user_id)
        return session