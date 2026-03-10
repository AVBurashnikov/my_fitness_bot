from keyboards.cancel_keyboard import cancel_keyboard, end_workout_keyboard
from keyboards.exercises import exercises_keyboard
from keyboards.main_menu import main_menu
from models.workout_session import WorkoutSession
from routers.message_router import MessageRouter
from services.exercise_service import ExerciseService
from services.workout_service import WorkoutService
from storage.memory_storage import MemoryStorage


class BotController:

    def __init__(self):

        self.storage = MemoryStorage()

        self.exercise_service = ExerciseService(self.storage)
        self.workout_service = WorkoutService(self.storage)

        self.router = MessageRouter(
            self.exercise_service,
            self.workout_service
        )

    async def handle_message(self, update, context):

        action = await self.router.route(update)

        user_id = update.effective_user.id
        text = update.message.text

        if action == "back":
            await update.message.reply_text(
                "Главное меню",
                reply_markup=main_menu()
            )

        elif action == "cancelling" and self.storage.get_state(user_id) == "adding_exercise":
            self.storage.clear_state(user_id)
            await update.message.reply_text(
                "Добавление упражнения отменено",
                reply_markup=exercises_keyboard(self.storage.exercises)
            )
            return

        elif action == "select_exercise":
            # Показываем клавиатуру упражнений
            await update.message.reply_text(
                "Выбери упражнение",
                reply_markup=exercises_keyboard(self.storage.exercises)
            )
            return

        elif action == "start_workout":
            self.workout_service.start_session(user_id, text)
            await update.message.reply_text(
                f"{text} выбран. Отправь +повторы",
                reply_markup=end_workout_keyboard()
            )

        elif action == "add_exercise":
            self.storage.set_state(user_id, "adding_exercise")
            await update.message.reply_text(
                "Введите название нового упражнения\nИли нажмите Отмена",
                reply_markup=cancel_keyboard()
            )
            return


        elif self.storage.get_state(user_id) == "adding_exercise":
            exercise_name = text.strip().title()
            if len(exercise_name) < 2:
                await update.message.reply_text("Название слишком короткое")
                return
            if not self.exercise_service.add_exercise(exercise_name):
                await update.message.reply_text("Такое упражнение уже есть")
                return
            # Сохраняем и очищаем состояние
            self.storage.clear_state(user_id)
            await update.message.reply_text(
                f"Упражнение '{exercise_name}' добавлено 💪",
                reply_markup=exercises_keyboard(self.storage.exercises)
            )
            return

        elif action == "record_set":
            reps = int(text.replace("+", ""))
            session: WorkoutSession = self.workout_service.record_set(user_id, reps)
            if not session:
                return
            set_no = session.count_sets()
            total = session.total_reps()
            rest = session.last_rest()
            msg = f"Подход: {set_no}\nПовторений: {reps}\nВсего: {total}"
            if rest:
                msg += f"\nОтдых: {rest} сек"
            await update.message.reply_text(msg)

        elif action == "finish_workout":
            session = self.workout_service.finish_session(user_id)
            if not session:
                return
            await update.message.reply_text(
                f"{session.exercise} завершено\n"
                f"Всего: {session.total_reps()}",
                reply_markup=exercises_keyboard(self.storage.exercises)
            )

    async def handle_start(self, update, context):
        """Обработка команды /start"""
        user = update.effective_user.first_name
        await update.message.reply_text(
            f"Привет, {user}! 💪\nДобро пожаловать в фитнес-трекер.",
            reply_markup=main_menu()
        )

    async def handle_help(self, update, context):
        """Обработка команды /help"""
        text = (
            "/start — начать работу с ботом\n"
            "/help — показать это сообщение\n\n"
            "Чтобы начать тренировку, нажми 'Начать упражнение'\n"
            "Чтобы добавить новое упражнение, нажми 'Добавить упражнение'\n"
            "После выбора упражнения отправляй подходы в формате +<число>\n"
            "Например: +20"
        )
        await update.message.reply_text(text, reply_markup=main_menu())