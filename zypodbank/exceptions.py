"""استثناهای کتابخانهٔ ZypodBank."""
from __future__ import annotations


class ZypodError(Exception):
    """خطای پایهٔ همهٔ استثناهای کتابخانه."""


class ZypodAuthError(ZypodError):
    """خطای احراز هویت (توکن نامعتبر/منقضی، OTP اشتباه)."""


class ZypodAPIError(ZypodError):
    """خطای برگشتی از سرور با کد وضعیت و بدنهٔ پاسخ."""

    def __init__(self, status: int, message: str, payload=None):
        super().__init__(f"[{status}] {message}")
        self.status = status
        self.message = message
        self.payload = payload


class ZypodRateLimitError(ZypodAPIError):
    """محدودیت نرخ درخواست (HTTP 429)."""
