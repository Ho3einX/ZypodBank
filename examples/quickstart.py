import asyncio
from zypodbank import ZypodClient

async def main():
    async with ZypodClient() as z:
        await z.handshake()
        mobile = input('شمارهٔ موبایل: ').strip()
        await z.request_otp(mobile)
        code = input('کد پیامک\u200cشده: ').strip()
        await z.verify_otp(code, mobile)
        profile = await z.account.get_my_profile()
        print('پروفایل:', profile)
        credit, cards, family = await z.gather(z.wallet.get_my_wallet_credit(), z.card.get_all_child_cards(), z.family.get_my_family_relations())
        print('موجودی:', credit)
        print('کارت\u200cها:', cards)
        print('خانواده:', family)
if __name__ == '__main__':
    asyncio.run(main())
