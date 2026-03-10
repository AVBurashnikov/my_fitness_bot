from telegram import ReplyKeyboardMarkup


def workout_keyboard():

    keyboard = [
        ["+5", "+10", "+15"],
        ["+20", "+25", "+30"],
        ["Закончить упражнение"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)