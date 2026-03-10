from telegram import ReplyKeyboardMarkup


def cancel_keyboard():
    keyboard = [["Отмена"]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

def end_workout_keyboard():
    keyboard = [["Завершить упражнение"]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)