<div align="center">

<img src=".github/zypod.png" alt="Zypod" width="120" height="120" />

<h1>ZypodBank</h1>

<b>کلاینت async و پرسرعت پایتون برای API اپلیکیشن زیپاد</b>
<br/>
<sub>حساب دیجیتال کودک و نوجوان بانک پاسارگاد، به‌صورت کتابخانه‌ی پایتونی</sub>

<br/><br/>

<img src="https://img.shields.io/badge/python-3.9%2B-blue?logo=python&logoColor=white" alt="python"/>
<img src="https://img.shields.io/badge/built%20with-httpx-7B4FFF" alt="httpx"/>
<img src="https://img.shields.io/badge/async-await-00A98F" alt="async"/>
<img src="https://img.shields.io/badge/License-MIT-green.svg" alt="license"/>
<img src="https://img.shields.io/badge/endpoints-204-orange" alt="endpoints"/>

</div>

<hr/>

<blockquote>
سلب مسئولیت: این یک کتابخانهٔ غیررسمی است که از طریق مهندسی معکوس اپلیکیشن رسمی زیپاد
(نسخهٔ 5.24.0) ساخته شده و هیچ وابستگی‌ای به بانک پاسارگاد یا شرکت کیدزی/فناپ ندارد.
فقط برای اهداف قانونی مانند پژوهش، آموزش، تست امنیت و هم‌کنش‌پذیری استفاده کنید.
مسئولیت استفاده با خودتان است.
</blockquote>

<br/>

<h2>ویژگی‌ها</h2>

<ul>
<li>کاملاً async و پرسرعت، بر پایهٔ httpx.AsyncClient با HTTP/2، connection pooling و اجرای موازی درخواست‌ها.</li>
<li>پوشش کامل ۲۰۴ اندپوینت در ۳۰ کنترلر (حساب، کیف‌پول، کارت، خانواده، قلک، وام، فروشگاه و غیره).</li>
<li>جریان ورود آماده: handshake، درخواست و تأیید کد یک‌بارمصرف (OTP) و مدیریت خودکار توکن.</li>
<li>لایهٔ رمزنگاری سازگار با اپ (AES) برای اندپوینت‌های رمز‌شده.</li>
<li>retry و backoff خودکار روی خطاهای شبکه، ۵xx و محدودیت نرخ (۴۲۹).</li>
<li>تست‌شده با pytest و respx.</li>
<li>بدون وابستگی سنگین، فقط httpx.</li>
</ul>

<br/>

<h2>نصب</h2>

<b>نصب مستقیم از گیت‌هاب (پیشنهادی):</b>

```bash
pip install "git+https://github.com/Ho3einX/ZypodBank.git"
```

<b>نصب همراه با پشتیبانی رمزنگاری:</b>

```bash
pip install "zypodbank[crypto] @ git+https://github.com/Ho3einX/ZypodBank.git"
```

<b>نصب برای توسعه:</b>

```bash
git clone https://github.com/Ho3einX/ZypodBank.git
cd ZypodBank
pip install -e ".[crypto,dev]"
```

<br/>

<h2>شروع سریع</h2>

```python
import asyncio
from zypodbank import ZypodClient

async def main():
    async with ZypodClient() as z:
        await z.handshake()
        await z.request_otp("09120000000")
        await z.verify_otp("1234", "09120000000")
        me = await z.account.get_my_profile()
        print(me)

asyncio.run(main())
```

<br/>

<h2>آموزش گام‌به‌گام</h2>

<h3>۱) ساخت کلاینت</h3>

```python
from zypodbank import ZypodClient, DeviceInfo

z = ZypodClient(
    sandbox=False,
    language="fa",
    http2=True,
    max_retries=2,
    timeout=30.0,
    device=DeviceInfo(device_name="MyApp", device_os_version="14"),
)
```

کلاینت از async context manager پشتیبانی می‌کند، بهتر است با async with استفاده کنید.
در غیر این صورت در پایان await z.aclose() را صدا بزنید.

<h3>۲) ورود</h3>

```python
await z.handshake()
await z.request_otp("09120000000")
await z.verify_otp("1234", "09120000000")
```

اگر از قبل توکن دارید:

```python
z.set_access_token("eyJ...", refresh="...")
```

تمدید توکن:

```python
await z.refresh_token()
```

<h3>۳) فراخوانی اندپوینت‌ها</h3>

```python
await z.account.get_my_profile()
await z.wallet.get_my_wallet_credit()
await z.card.get_all_child_cards()
await z.family.get_my_family_relations()
await z.piggy.get_my_children_piggies()

await z.card.issue_child_card(json={"childSsoId": 123, "cardTypeId": 2})
await z.locale.get_cities(params={"stateId": 8})
```

<h3>۴) اجرای موازی</h3>

```python
credit, cards, family = await z.gather(
    z.wallet.get_my_wallet_credit(),
    z.card.get_all_child_cards(),
    z.family.get_my_family_relations(),
)
```

<h3>۵) فراخوانی مسیر دلخواه</h3>

```python
await z.call("POST", "/api/SomeController/SomeAction", json={...})
```

<h3>۶) مدیریت خطا</h3>

```python
from zypodbank import ZypodAuthError, ZypodAPIError, ZypodRateLimitError

try:
    await z.account.get_my_profile()
except ZypodAuthError:
    await z.refresh_token()
except ZypodRateLimitError as e:
    print("محدودیت نرخ:", e.status)
except ZypodAPIError as e:
    print("خطای سرور:", e.status, e.message)
```

<br/>

<h2>رمزنگاری، توضیح کامل</h2>

اپلیکیشن زیپاد چند لایهٔ رمزنگاری دارد. این کتابخانه لایهٔ مربوط به ارتباط با سرور را
بازسازی کرده است. در ادامه هر بخش کامل توضیح داده می‌شود.

<h3>لایهٔ انتقال (TLS)</h3>

تمام ترافیک روی HTTPS/TLS انجام می‌شود. در فایل network_security_config اپ فقط
دامنه‌های bakidz.ir، pod.ir، sandbox.pod.ir و sandbox.podspace.ir مجاز شده‌اند.
در سطح این فایل، سنجاق‌کردن گواهی (certificate pinning) تعریف نشده و تنها در صورت
فعال بودن از طریق CertificatePinner در OkHttp اعمال می‌شود. امنیت واقعی ارتباط بر
عهدهٔ همین لایهٔ TLS است.

<h3>دست‌دهی و کلید نشست (Handshake)</h3>

جریان کار با فراخوانی POST /api/Device/Handshake آغاز می‌شود. بدنهٔ درخواست شامل نام
دستگاه، نام و نسخهٔ اپ و سیستم‌عامل است. پاسخ سرور فقط یک مقدار keyId برمی‌گرداند.
این keyId در هدر همهٔ درخواست‌های بعدی (هدر keyId) و در بدنهٔ درخواست‌های ورود
(RequestOtp، VerifyOtp، RefreshToken) قرار می‌گیرد و به‌عنوان شناسهٔ نشست عمل می‌کند.
کتابخانه این مقدار را به‌طور خودکار ذخیره و به درخواست‌ها اضافه می‌کند.

<h3>احراز هویت و توکن</h3>

پس از handshake، با RequestOtp کد یک‌بارمصرف ارسال و با VerifyOtp تأیید می‌شود و در
پاسخ accessToken و refreshToken به دست می‌آید. accessToken در هدر Authorization به شکل
Bearer قرار می‌گیرد. تمدید توکن از طریق RefreshToken و ابطال آن از طریق RevokeToken انجام می‌شود.

<h3>رمزنگاری لایهٔ payload (AES)</h3>

برخی مقادیر حساس پیش از ارسال، در سطح بدنهٔ درخواست رمز می‌شوند. الگوریتم مورد استفادهٔ
اپ دقیقاً به این صورت است:

<ul>
<li>الگوریتم: AES در حالت ECB با padding از نوع PKCS5 (معادل PKCS7).</li>
<li>خروجی: متن رمز‌شده با Base64 کدگذاری می‌شود.</li>
<li>کلید: به‌صورت پویا از تاریخِ روز ساخته می‌شود. اپ ابتدا تاریخ جاری را با الگوی
MM#yy@dd قالب‌بندی می‌کند و سپس تعدادی کاراکتر از یک رشتهٔ ثابت درون‌برنامه‌ای
(MYDGce4F) را به آن می‌چسباند تا یک کلید ۱۶ بایتی (AES-128) بسازد.</li>
</ul>

نمونهٔ استفاده در این کتابخانه:

```python
from zypodbank import crypto

enc = crypto.encrypt("متن محرمانه")
dec = crypto.decrypt(enc)

key = crypto.derive_key()
```

برای ارسال بدنهٔ رمز‌شده روی هر اندپوینت کافی است encrypt=True بدهید:

```python
await z.encryption.encrypt(json={"value": "..."}, encrypt=True)
```

برای کار این بخش بستهٔ pycryptodome لازم است که با نصب نسخهٔ crypto همراه می‌شود.

<h3>تحلیل امنیتی این لایه</h3>

این لایهٔ AES امنیت واقعی فراهم نمی‌کند و تنها یک ابهام‌سازی ساده است، به سه دلیل:

<ul>
<li>کلید ایستا و قابل‌پیش‌بینی است. چون فقط از تاریخِ روز به‌علاوهٔ یک رشتهٔ ثابتِ
موجود در خود کد ساخته می‌شود، هر کسی که اپ را باز کند می‌تواند کلید هر روز را بازتولید کند.</li>
<li>حالت ECB استفاده شده است. در این حالت IV وجود ندارد و بلوک‌های یکسانِ ورودی به
بلوک‌های یکسانِ خروجی تبدیل می‌شوند، که الگوی داده را فاش می‌کند و قطعی (deterministic) است.</li>
<li>کلید در سمت کلاینت است و از سرور نمی‌آید، پس رازی بین کلاینت و سرور محسوب نمی‌شود.</li>
</ul>

نتیجه اینکه این لایه نباید جایگزین TLS در نظر گرفته شود. این یک ضعف خودِ اپ است، نه این
کتابخانه، و صرفاً برای سازگاری بازسازی شده است.

<h3>رمزنگاری سمت دستگاه در خود اپ</h3>

برای کامل بودن تصویر، اپ رسمی این موارد را هم به کار می‌برد (این‌ها در این کتابخانهٔ
کلاینت لازم نیستند و فقط برای مرجع ذکر می‌شوند):

<ul>
<li>پایگاه‌دادهٔ محلی با SQLCipher رمز می‌شود (کتابخانهٔ native libsqlcipher و SupportFactory).</li>
<li>کلیدها در AndroidKeyStore نگهداری می‌شوند و امضا با SHA256withRSA و SHA512withRSA انجام می‌شود.</li>
<li>مقادیر حساس محلی با EncryptedSharedPreferences و MasterKey (طرح AES256) ذخیره می‌شوند.</li>
<li>در بخش‌هایی از Google Tink با AES/GCM/NoPadding و AES/GCM-SIV استفاده شده است.</li>
</ul>

<br/>

<h2>اندپوینت‌ها</h2>

فهرست کامل متدها و مسیرها در پوشهٔ docs قرار دارد. نمونه‌ای از کنترلرها:

<table>
<tr><th>کنترلر</th><th>namespace</th><th>کاربرد</th></tr>
<tr><td>Account</td><td>z.account</td><td>پروفایل، ورود، OTP، توکن</td></tr>
<tr><td>Wallet</td><td>z.wallet</td><td>کیف‌پول و موجودی</td></tr>
<tr><td>Card</td><td>z.card</td><td>صدور و مدیریت زی‌کارت</td></tr>
<tr><td>Family</td><td>z.family</td><td>فرزندان و روابط خانوادگی</td></tr>
<tr><td>Piggy</td><td>z.piggy</td><td>قلک کودک</td></tr>
<tr><td>Loan</td><td>z.loan</td><td>وام و اقساط</td></tr>
<tr><td>ShopCenter</td><td>z.shop_center</td><td>فروشگاه و خرید</td></tr>
<tr><td>BaseInfo</td><td>z.base_info</td><td>اطلاعات پایه، بنر، سؤالات متداول</td></tr>
</table>

<br/>

<h2>تست</h2>

```bash
pip install -e ".[dev]"
pytest -q
```

<br/>

<h2>مشارکت</h2>

Pull Request و Issue خوش‌آمد است. لطفاً تغییرات را همراه با تست بفرستید.

<h2>مجوز</h2>

این پروژه تحت مجوز MIT منتشر شده است.

<div align="center">
<sub>ساخته‌شده برای جامعهٔ توسعه‌دهندگان ایرانی</sub>
</div>
