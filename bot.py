import os
import logging
from telegram import (
    Update,
    InlineQueryResultArticle,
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

# Прямая HTTPS-ссылка на GitHub Pages (открывается как WebApp в личке с ботом)
WEB_APP_URL = os.getenv('WEB_APP_URL', 'https://egarikmeow.github.io/newyear/')

# Ссылка вида https://t.me/HaNYForBot/app (если создашь Mini App через /newapp).
# Если не задана, используется WEB_APP_URL.
TELEGRAM_APP_LINK = os.getenv('TELEGRAM_APP_LINK', WEB_APP_URL)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('❤️ Открыть сердечко', web_app=WebAppInfo(url=WEB_APP_URL))]
    ])
    await update.message.reply_text(
        'Привет! Нажмите кнопку ниже или напишите в любом чате:\n'
        f'`@{context.bot.username} сердце`',
        reply_markup=keyboard,
        parse_mode='Markdown'
    )


async def heart_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('❤️ Открыть сердечко', url=TELEGRAM_APP_LINK)]
    ])
    await update.message.reply_text(
        '❤️ С Новым годом!',
        reply_markup=keyboard
    )


async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Лог, чтобы видеть в консоли, приходит ли запрос
    logger.info("INLINE QUERY received: %r", update.inline_query.query)

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton('❤️ Открыть сердечко', url=TELEGRAM_APP_LINK)]
    ])

    results = [
        InlineQueryResultArticle(
            id='heart_new_year',
            title='❤️ Сердце — С Новым годом!',
            description='Нажмите, чтобы отправить ссылку на мини-апп',
            input_message_content=InputTextMessageContent(
                '❤️ С Новым годом! Откройте анимацию сердца:\n' + TELEGRAM_APP_LINK
            ),
            reply_markup=keyboard,
        )
    ]

    await update.inline_query.answer(results, cache_time=0)


def main():
    if not BOT_TOKEN:
        raise SystemExit('Укажите BOT_TOKEN в .env или переменных окружения')

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('heart', heart_command))
    app.add_handler(InlineQueryHandler(inline_query))

    logger.info('Бот запущен, слушаю сообщения и inline_query...')

    # Явно указываем, какие типы обновлений запрашивать у Telegram
    app.run_polling(allowed_updates=['message', 'inline_query'])


if __name__ == '__main__':
    main()