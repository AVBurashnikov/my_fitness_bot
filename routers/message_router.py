class MessageRouter:

    def __init__(self, exercise_service, workout_service):

        self.exercise_service = exercise_service
        self.workout_service = workout_service

    async def route(self, update):

        text = update.message.text
        user_id = update.message.from_user.id

        if text == "Начать упражнение":
            return "select_exercise"

        if text == "➕ Добавить упражнение":
            return "add_exercise"

        if text == "⬅ Назад":
            return "back"

        if text == "Завершить упражнение":
            return "finish_workout"

        if text.startswith("+"):
            return "record_set"

        if text in self.exercise_service.list_exercises():
            return "start_workout"

        if text == "Отмена":
            return "cancelling"

        return "unknown"