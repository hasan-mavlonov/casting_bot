import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str
    group_chat_id: int
    telegram_invite_link: str
    instagram_url: str
    skip_membership_check: bool
    admin_ids: list[int]


def str_to_bool(value: str) -> bool:
    return value.lower() in {"true", "1", "yes", "y"}


def parse_admin_ids(value: str) -> list[int]:
    if not value.strip():
        return []
    return [int(x.strip()) for x in value.split(",") if x.strip()]


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN", "")
    group_chat_id = int(os.getenv("GROUP_CHAT_ID", "-1001234567890"))
    telegram_invite_link = os.getenv("TELEGRAM_INVITE_LINK", "")
    instagram_url = os.getenv("INSTAGRAM_URL", "")
    skip_membership_check = str_to_bool(os.getenv("SKIP_MEMBERSHIP_CHECK", "False"))
    admin_ids = parse_admin_ids(os.getenv("ADMIN_IDS", ""))

    if not bot_token:
        raise ValueError("BOT_TOKEN is missing in environment variables.")

    if not telegram_invite_link:
        raise ValueError("TELEGRAM_INVITE_LINK is missing in environment variables.")

    if not instagram_url:
        raise ValueError("INSTAGRAM_URL is missing in environment variables.")

    return Config(
        bot_token=bot_token,
        group_chat_id=group_chat_id,
        telegram_invite_link=telegram_invite_link,
        instagram_url=instagram_url,
        skip_membership_check=skip_membership_check,
        admin_ids=admin_ids,
    )