import os
import logging
from telegram import (
    Update,
    InlineQueryResultArticle,
    InlineQueryResultsButton,
    InputTextMessageContent,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    InlineQueryHandler,
    ContextTypes,
)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Отключаем шумные логгеры
logging.basicConfig(level=logging.WARNING, format='%(message)s')
for name in ('httpx', 'httpcore', 'telegram', 'telegram.ext'):
    logging.getLogger(name).setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv('BOT_TOKEN', '')
WEB_APP_URL = os.getenv('WEB_APP_URL', 'https://egarikmeow.github.io/newyear/')
MINI_APP_LINK = os.getenv('MINI_APP_LINK', 'https://t.me/HaNYForBot/egarikny')


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('тык сюда!!', web_app=WebAppInfo(url=WEB_APP_URL))]
    ])
    await update.message.reply_text(
        'Привет! Нажмите кнопку ниже или напишите в любом чате:\n'
        f'`@{context.bot.username} сердце`',
        reply_markup=keyboard,
        parse_mode='Markdown'
    )


async def heart_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('тык сюда!!', url=MINI_APP_LINK)]
    ])
    await update.message.reply_text(
        'привет! нажми ниже ❤️',
        reply_markup=keyboard
    )


async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('тык сюда!!', url=MINI_APP_LINK)]
    ])

    results = [
        InlineQueryResultArticle(
            id='heart_new_year',
            title='новый год ❤️',
            description='нажми для мини-аппа',
            input_message_content=InputTextMessageContent(
                'привет! нажми ниже ❤️'
            ),
            reply_markup=keyboard,
        )
    ]

    await update.inline_query.answer(
        results,
        cache_time=0,
        button=InlineQueryResultsButton(
            text='Открыть мини-апп ❤️',
            web_app=WebAppInfo(url=WEB_APP_URL),
        ),
    )


def main():
    if not BOT_TOKEN:
        raise SystemExit('Укажите BOT_TOKEN в .env или переменных окружения')

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('heart', heart_command))
    app.add_handler(InlineQueryHandler(inline_query))

    print('Бот запущен')
    app.run_polling(allowed_updates=['message', 'inline_query'])


if __name__ == '__main__':
    main()