"""ZypodBank — کلاینت async و غیررسمی پایتون برای API اپلیکیشن زیپاد (بانک پاسارگاد).

نمونهٔ سریع::

    import asyncio
    from zypodbank import ZypodClient

    async def main():
        async with ZypodClient() as z:
            await z.handshake()
            await z.request_otp("09120000000")
            await z.verify_otp(input("کد: "))
            print(await z.account.get_my_profile())

    asyncio.run(main())
"""
from .client import (
    PROD_BASE_URL,
    SANDBOX_BASE_URL,
    DeviceInfo,
    Session,
    ZypodClient,
    __version__,
)
from .exceptions import (
    ZypodAPIError,
    ZypodAuthError,
    ZypodError,
    ZypodRateLimitError,
)

__all__ = [
    "ZypodClient",
    "DeviceInfo",
    "Session",
    "ZypodError",
    "ZypodAuthError",
    "ZypodAPIError",
    "ZypodRateLimitError",
    "PROD_BASE_URL",
    "SANDBOX_BASE_URL",
    "__version__",
]
