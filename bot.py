import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
SOURCE_CHAT_ID = int(os.getenv("SOURCE_CHAT_ID", "0"))
TARGET_CHAT_ID = int(os.getenv("TARGET_CHAT_ID", "0"))


async def forward_from_channel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if not message:
        return

    # Пересылаем сообщение из исходного канала в целевой
    await context.bot.copy_message(
        chat_id=TARGET_CHAT_ID,
        from_chat_id=SOURCE_CHAT_ID,
        message_id=message.message_id,
    )


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN в .env или переменных окружения")
    if not SOURCE_CHAT_ID or not TARGET_CHAT_ID:
        raise RuntimeError("Не заданы SOURCE_CHAT_ID и/или TARGET_CHAT_ID в .env или переменных окружения")

    app = Application.builder().token(BOT_TOKEN).build()

    # Ловим все сообщения из исходного канала
    app.add_handler(
        MessageHandler(
            filters.Chat(chat_id=SOURCE_CHAT_ID) & ~filters.StatusUpdate.ALL,
            forward_from_channel,
        )
    )

    app.run_polling()


if __name__ == "__main__":
    main()

