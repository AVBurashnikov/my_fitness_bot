class MemoryStorage:

    def __init__(self):

        self.exercises = [
            "Pushups",
            "Pullups",
            "Squats",
            "Plank"
        ]

        self.user_states = {}
        self.active_sessions = {}
        self.history = {}

    def set_state(self, user_id, state):
        self.user_states[user_id] = state

    def get_state(self, user_id):
        return self.user_states.get(user_id)

    def clear_state(self, user_id):
        if user_id in self.user_states:
            del self.user_states[user_id]

    def set_session(self, user_id, session):
        self.active_sessions[user_id] = session

    def get_session(self, user_id):
        return self.active_sessions.get(user_id)

    def clear_session(self, user_id):
        if user_id in self.active_sessions:
            del self.active_sessions[user_id]

    def save_session(self, user_id, session):
        if user_id not in self.history:
            self.history[user_id] = []
        self.history[user_id].append(session)