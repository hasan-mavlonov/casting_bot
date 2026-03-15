from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from config import Config
from keyboards.main import start_keyboard
from services.membership import is_user_in_group

router = Router()


def setup_start_handlers(config: Config) -> Router:
    local_router = Router()

    @local_router.message(F.text == "/start")
    async def start_handler(message: Message) -> None:
        text = (
            "Welcome to Brand Center Casting!\n\n"
            "To continue, please complete the steps below:"
        )

        await message.answer(
            text,
            reply_markup=start_keyboard(
                telegram_link=config.telegram_invite_link,
                instagram_link=config.instagram_url,
            ),
        )

    @local_router.callback_query(F.data == "check_subscription")
    async def check_subscription_handler(callback: CallbackQuery) -> None:
        user_id = callback.from_user.id

        is_member = await is_user_in_group(
            bot=callback.bot,
            group_chat_id=config.group_chat_id,
            user_id=user_id,
            skip_check=config.skip_membership_check,
        )

        if is_member:
            await callback.message.answer(
                "✅ Verification successful.\n"
                "You can continue to the casting stage."
            )
        else:
            await callback.message.answer(
                "❌ We could not verify your Telegram group membership yet.\n\n"
                "Please make sure you joined the group and try again."
            )

        await callback.answer()

    return local_router