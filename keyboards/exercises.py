from telegram import ReplyKeyboardMarkup


def exercises_keyboard(exercises):

    keyboard = []
    row = []

    for ex in exercises:

        row.append(ex)

        if len(row) == 2:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    keyboard.append(["➕ Добавить упражнение"])
    keyboard.append(["⬅ Назад"])

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)