import os
from typing import List

from dotenv import load_dotenv

load_dotenv()


def _parse_topic_link(link: str):
    """t.me/c/4336605612/3 -> (-1004336605612, 3). (0, None) if invalid."""
    import re
    m = re.search(r"t\.me/c/(\d+)(?:/(\d+))?", link or "")
    if not m:
        return 0, None
    return int("-100" + m.group(1)), (int(m.group(2)) if m.group(2) else None)


class Config:
    """Configuration class for the Telegram Key Shop Bot"""

    # Bot Configuration
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    ADMIN_IDS: List[int] = list(
        map(int, filter(None, os.getenv("ADMIN_IDS", "").split(",")))
    )

    # Payment Configuration
    PAYMENT_VERIFICATION_GROUP_ID: int = int(
        os.getenv("PAYMENT_VERIFICATION_GROUP_ID", "0")
    )

    # Shop Configuration
    SHOP_NAME: str = os.getenv("SHOP_NAME", "Key Shop")
    SHOP_USERNAME: str = os.getenv("SHOP_USERNAME", "@keyshop")
    OFFICIAL_CHANNEL: str = os.getenv("OFFICIAL_CHANNEL", "")
    SUPPORT_USERNAME: str = os.getenv("SUPPORT_USERNAME", "")

    # Bot Settings
    MAINTENANCE_MODE: bool = os.getenv("MAINTENANCE_MODE", "false").lower() == "true"
    BROADCAST_CHUNK_SIZE: int = int(os.getenv("BROADCAST_CHUNK_SIZE", "50"))
    BROADCAST_DELAY_SECONDS: int = int(os.getenv("BROADCAST_DELAY_SECONDS", "1"))

    # Daily backup target chat/group (0 = feature off). Accepts either a
    # numeric chat id (-100...) or a t.me/c/<id>/<topic> link.
    @staticmethod
    def _env_int(name: str, default: int = 0) -> int:
        try:
            return int(os.getenv(name, "") or default)
        except (TypeError, ValueError):
            return default

    _db_bak_raw = os.getenv("STORE_DATABASE_BACKUP", "").strip()
    if "t.me/" in _db_bak_raw:
        DB_BACKUP_GROUP_ID, DB_BACKUP_THREAD_ID = _parse_topic_link(_db_bak_raw)
    else:
        DB_BACKUP_GROUP_ID = _env_int("STORE_DATABASE_BACKUP")
        DB_BACKUP_THREAD_ID = None

    # Reseller Configuration
    RESELLER_SYSTEM_ENABLED: bool = (
        os.getenv("RESELLER_SYSTEM_ENABLED", "false").lower() == "true"
    )

    # Reseller sale alerts -> group topic. Set RESELLER_SALES_LINK to a
    # t.me/c/<id>/<topic> link, e.g. https://t.me/c/4336605612/3
    RESELLER_SALES_CHAT_ID: int = 0
    RESELLER_SALES_THREAD_ID = None
    _sales_chat, _sales_thread = _parse_topic_link(
        os.getenv("RESELLER_SALES_LINK", ""))
    RESELLER_SALES_CHAT_ID = _sales_chat
    RESELLER_SALES_THREAD_ID = _sales_thread

    @classmethod
    def validate(cls) -> bool:
        """Validate required configuration"""
        if not cls.BOT_TOKEN:
            raise ValueError("BOT_TOKEN is required")
        if not cls.ADMIN_IDS:
            raise ValueError("ADMIN_IDS is required")
        return True
