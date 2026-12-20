from __future__ import annotations
import base64
from datetime import datetime
try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    _BACKEND = 'pycryptodome'
except Exception:
    AES = None
    _BACKEND = None
_STATIC = 'MYDGce4F'

def derive_key(now: datetime | None=None) -> bytes:
    now = now or datetime.now()
    base = now.strftime('%m#%y@%d')
    s = _STATIC
    key_str = base + s[2] + s[4] + s[3] + s[7] + s[2] + s[6] + s[5] + s[2]
    key = key_str.encode('utf-8')
    return (key + b'\x00' * 16)[:16]

def _require_backend() -> None:
    if AES is None:
        raise RuntimeError('برای رمزنگاری به pycryptodome نیاز است: pip install pycryptodome')

def encrypt(plaintext: str, key: bytes | None=None) -> str:
    _require_backend()
    key = key or derive_key()
    cipher = AES.new(key, AES.MODE_ECB)
    ct = cipher.encrypt(pad(plaintext.encode('utf-8'), AES.block_size))
    return base64.b64encode(ct).decode('ascii')

def decrypt(ciphertext_b64: str, key: bytes | None=None) -> str:
    _require_backend()
    key = key or derive_key()
    cipher = AES.new(key, AES.MODE_ECB)
    pt = unpad(cipher.decrypt(base64.b64decode(ciphertext_b64)), AES.block_size)
    return pt.decode('utf-8')
