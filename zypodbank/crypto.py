"""رمزنگاری سازگار با کلاینت رسمی زیپاد.

این ماژول همان الگوریتم رمزنگاری لایهٔ payload اپلیکیشن رسمی را بازسازی می‌کند
(AES/ECB/PKCS5Padding با کلیدِ مشتق‌شده از تاریخ). این صرفاً برای هم‌کنش‌پذیری
(interoperability) است.

⚠️ هشدار امنیتی: کلید این لایه ایستا و قابل‌پیش‌بینی است (از تاریخِ روز + یک رشتهٔ
ثابت ساخته می‌شود) و حالت ECB نیز بدون IV است. این یک ضعف شناخته‌شدهٔ خود اپ است،
نه انتخاب این کتابخانه؛ امنیت واقعی بر عهدهٔ TLS است.
"""
from __future__ import annotations

import base64
from datetime import datetime

try:
    from Crypto.Cipher import AES  # pycryptodome
    from Crypto.Util.Padding import pad, unpad
    _BACKEND = "pycryptodome"
except Exception:  # pragma: no cover
    AES = None
    _BACKEND = None

# رشتهٔ ثابت استخراج‌شده از خود اپ (کلاس cz2.m4945s)
_STATIC = "MYDGce4F"


def derive_key(now: datetime | None = None) -> bytes:
    """کلید AES را دقیقاً مطابق تابع `cz2.m4945s(true)` اپ می‌سازد.

    اپ تاریخِ روز را با الگوی ``MM#yy@dd`` قالب‌بندی می‌کند و سپس کاراکترهایی از
    رشتهٔ ثابت ``MYDGce4F`` را جایگزین می‌کند. نتیجهٔ ۱۶ کاراکتری، کلید AES-128 است.
    """
    now = now or datetime.now()
    # معادل SimpleDateFormat("MM#yy@dd")
    base = now.strftime("%m#%y@%d")
    # بازسازی ترتیب جایگزینی کاراکترهای ثابت در اپ
    s = _STATIC
    key_str = (
        base
        + s[2] + s[4] + s[3] + s[7]  # ترکیب کاراکترهای ثابت
        + s[2] + s[6] + s[5] + s[2]
    )
    key = key_str.encode("utf-8")
    # AES کلید ۱۶/۲۴/۳۲ بایتی می‌خواهد؛ مطابق اپ به ۱۶ بایت می‌رسانیم
    return (key + b"\0" * 16)[:16]


def _require_backend() -> None:
    if AES is None:
        raise RuntimeError(
            "برای رمزنگاری به pycryptodome نیاز است: pip install pycryptodome"
        )


def encrypt(plaintext: str, key: bytes | None = None) -> str:
    """متن را با AES/ECB/PKCS5 رمز و Base64 برمی‌گرداند (سازگار با اپ)."""
    _require_backend()
    key = key or derive_key()
    cipher = AES.new(key, AES.MODE_ECB)
    ct = cipher.encrypt(pad(plaintext.encode("utf-8"), AES.block_size))
    return base64.b64encode(ct).decode("ascii")


def decrypt(ciphertext_b64: str, key: bytes | None = None) -> str:
    """خروجی رمز‌شدهٔ اپ را به متن اصلی برمی‌گرداند."""
    _require_backend()
    key = key or derive_key()
    cipher = AES.new(key, AES.MODE_ECB)
    pt = unpad(cipher.decrypt(base64.b64decode(ciphertext_b64)), AES.block_size)
    return pt.decode("utf-8")
