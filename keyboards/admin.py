from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def finish_photos_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Готово",
                    callback_data="finish_participant_photos"
                )
            ]
        ]
    )