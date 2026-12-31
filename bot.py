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

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен из @BotFather
BOT_TOKEN = os.getenv('BOT_TOKEN', '')

# Прямая HTTPS-ссылка на GitHub Pages (нужна для WebAppInfo)
WEB_APP_URL = os.getenv('WEB_APP_URL', 'https://egarikmeow.github.io/newyear/')

# Прямая ссылка на Mini App из @BotFather (/newapp).
# Именно она заставляет Telegram открыть мини-апп во встроенном окне, а не в браузере.
# Если короткое имя при создании было другим (не "app") — замените суффикс.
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
    logger.info("INLINE QUERY received: %r", update.inline_query.query)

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

    # Кнопка над списком результатов, чтобы можно было открыть мини-апп сразу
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

    logger.info('Бот запущен, слушаю сообщения и inline_query...')
    app.run_polling(allowed_updates=['message', 'inline_query'])


if __name__ == '__main__':
    main()