from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def start_keyboard(telegram_link: str, instagram_link: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📢 Join Telegram group",
                    url=telegram_link,
                )
            ],
            [
                InlineKeyboardButton(
                    text="📸 Follow Instagram",
                    url=instagram_link,
                )
            ],
            [
                InlineKeyboardButton(
                    text="✅ Check subscription",
                    callback_data="check_subscription",
                )
            ],
        ]
    )