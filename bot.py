from telegram.ext import ApplicationBuilder, MessageHandler, filters, CommandHandler
from config import TOKEN
from controllers.bot_controller import BotController


controller = BotController()


async def message_handler(update, context):
    await controller.handle_message(update, context)

async def start_handler(update, context):
    await controller.handle_start(update, context)

async def help_handler(update, context):
    await controller.handle_help(update, context)


def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # команды
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("help", help_handler))
    # остальные сообщения
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler)
    )

    print("Bot started...")

    app.run_polling()

    print("Bot stopped.")


if __name__ == "__main__":
    main()