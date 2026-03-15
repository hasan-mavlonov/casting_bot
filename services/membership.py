from aiogram import Bot
from aiogram.enums.chat_member_status import ChatMemberStatus


async def is_user_in_group(
    bot: Bot,
    group_chat_id: int,
    user_id: int,
    skip_check: bool = False,
) -> bool:
    if skip_check:
        return True

    try:
        member = await bot.get_chat_member(chat_id=group_chat_id, user_id=user_id)

        return member.status in {
            ChatMemberStatus.MEMBER,
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.CREATOR,
        }
    except Exception:
        return False