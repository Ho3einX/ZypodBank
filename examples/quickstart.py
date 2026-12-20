"""نمونهٔ سریع استفاده از کتابخانهٔ ZypodBank.

اجرا:  python examples/quickstart.py
"""
import asyncio

from zypodbank import ZypodClient


async def main():
    async with ZypodClient() as z:
        # ۱) دست‌دهی (handshake) و گرفتن keyId
        await z.handshake()

        # ۲) ورود با شمارهٔ موبایل و کد یک‌بارمصرف
        mobile = input("شمارهٔ موبایل: ").strip()
        await z.request_otp(mobile)
        code = input("کد پیامک‌شده: ").strip()
        await z.verify_otp(code, mobile)

        # ۳) حالا می‌توانید همهٔ اندپوینت‌ها را صدا بزنید
        profile = await z.account.get_my_profile()
        print("پروفایل:", profile)

        # ۴) چند درخواست به‌صورت موازی (پرسرعت)
        credit, cards, family = await z.gather(
            z.wallet.get_my_wallet_credit(),
            z.card.get_all_child_cards(),
            z.family.get_my_family_relations(),
        )
        print("موجودی:", credit)
        print("کارت‌ها:", cards)
        print("خانواده:", family)


if __name__ == "__main__":
    asyncio.run(main())
