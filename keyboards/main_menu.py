from telegram import ReplyKeyboardMarkup


def main_menu():

    keyboard = [
        ["Начать упражнение"],
        ["Статистика"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)