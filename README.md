<div align="center">

<img src=".github/zypod.png" alt="Zypod" width="120" height="120" />

# ZypodBank

**کلاینت async و پرسرعت پایتون برای API اپلیکیشن زیپاد**
<br/>
<sub>حساب دیجیتال کودک و نوجوان بانک پاسارگاد — به‌صورت کتابخانه‌ی پایتونی</sub>

<br/>

[![Python](https://img.shields.io/badge/python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![httpx](https://img.shields.io/badge/built%20with-httpx-7B4FFF)](https://www.python-httpx.org/)
[![asyncio](https://img.shields.io/badge/async-await-00A98F)](https://docs.python.org/3/library/asyncio.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Endpoints](https://img.shields.io/badge/endpoints-204-orange)](docs/ENDPOINTS.md)

</div>

---

> ⚠️ **سلب مسئولیت:** این یک کتابخانهٔ **غیررسمی** است که از طریق مهندسی معکوس اپلیکیشن
> رسمی زیپاد (نسخهٔ `5.24.0`) ساخته شده و هیچ وابستگی‌ای به بانک پاسارگاد یا شرکت کیدزی/فناپ ندارد.
> فقط برای اهداف قانونی مانند پژوهش، آموزش، تست امنیت و هم‌کنش‌پذیری استفاده کنید. مسئولیت استفاده با خودتان است.

<br/>

## ✨ ویژگی‌ها

- ⚡️ **کاملاً async و پرسرعت** — بر پایهٔ `httpx.AsyncClient` با **HTTP/2**، **connection pooling** و اجرای **موازی** درخواست‌ها.
- 🧩 **پوشش کامل ۲۰۴ اندپوینت** در ۳۰ کنترلر (حساب، کیف‌پول، کارت، خانواده، قلک، وام، فروشگاه و ...).
- 🔐 **جریان ورود آماده** — handshake، درخواست و تأیید کد یک‌بارمصرف (OTP)، و مدیریت خودکار توکن.
- 🧮 **لایهٔ رمزنگاری سازگار با اپ** (AES) برای اندپوینت‌های رمز‌شده.
- 🔁 **retry و backoff خودکار** روی خطاهای شبکه، ۵xx و محدودیت نرخ (۴۲۹).
- 🧪 **تست‌شده** با `pytest` + `respx`.
- 🐍 بدون وابستگی سنگین؛ فقط `httpx`.

<br/>

## 📦 نصب

### نصب مستقیم از گیت‌هاب (پیشنهادی)

```bash
pip install "git+https://github.com/Ho3einX/ZypodBank.git"
```

نصب همراه با پشتیبانی رمزنگاری:

```bash
pip install "zypodbank[crypto] @ git+https://github.com/Ho3einX/ZypodBank.git"
```

### نصب نسخهٔ مشخص (تگ/برنچ)

```bash
pip install "git+https://github.com/Ho3einX/ZypodBank.git@main"
```

### نصب برای توسعه

```bash
git clone https://github.com/Ho3einX/ZypodBank.git
cd ZypodBank
pip install -e ".[crypto,dev]"
```

<br/>

## 🚀 شروع سریع

```python
import asyncio
from zypodbank import ZypodClient

async def main():
    async with ZypodClient() as z:
        # ۱) دست‌دهی و گرفتن keyId
        await z.handshake()

        # ۲) ورود با شمارهٔ موبایل + کد یک‌بارمصرف
        await z.request_otp("09120000000")
        await z.verify_otp("1234", "09120000000")   # کد پیامک‌شده

        # ۳) حالا هر اندپوینتی در دسترس است
        me = await z.account.get_my_profile()
        print(me)

asyncio.run(main())
```

<br/>

## 🧭 آموزش گام‌به‌گام (فارسی)

### ۱) ساخت کلاینت

```python
from zypodbank import ZypodClient, DeviceInfo

z = ZypodClient(
    sandbox=False,          # True برای محیط تست (sandbox-mobileapi.bakidz.ir)
    language="fa",
    http2=True,             # HTTP/2 برای سرعت بیشتر
    max_retries=2,          # تعداد تلاش مجدد خودکار
    timeout=30.0,
    device=DeviceInfo(device_name="MyApp", device_os_version="14"),
)
```

> کلاینت از پروتکل `async context manager` پشتیبانی می‌کند؛ بهتر است با `async with`
> استفاده کنید تا اتصال‌ها درست بسته شوند. در غیر این صورت در پایان `await z.aclose()` را صدا بزنید.

### ۲) ورود (Authentication)

جریان ورود سه مرحله دارد:

```python
await z.handshake()                      # keyId می‌گیرد
await z.request_otp("09120000000")       # پیامک کد ارسال می‌شود
await z.verify_otp("1234", "09120000000")  # توکن‌ها ذخیره می‌شوند
```

اگر از قبل توکن دارید:

```python
z.set_access_token("eyJ...", refresh="...")
```

تمدید توکن:

```python
await z.refresh_token()
```

### ۳) فراخوانی اندپوینت‌ها

هر کنترلر یک `namespace` است و هر اندپوینت یک متد async با نام `snake_case`:

```python
await z.account.get_my_profile()
await z.wallet.get_my_wallet_credit()
await z.card.get_all_child_cards()
await z.family.get_my_family_relations()
await z.piggy.get_my_children_piggies()
```

ارسال بدنه یا پارامتر درخواست:

```python
await z.card.issue_child_card(json={"childSsoId": 123, "cardTypeId": 2})
await z.locale.get_cities(params={"stateId": 8})
```

> نام دقیق فیلدهای بدنه را می‌توانید از رفتار اپ کشف کنید؛ این کتابخانه بدنه را بدون
> تغییر به سرور می‌فرستد، پس هر ساختاری را می‌توانید پاس بدهید.

### ۴) اجرای موازی (پرسرعت)

برای گرفتن چند منبع به‌طور هم‌زمان:

```python
credit, cards, family = await z.gather(
    z.wallet.get_my_wallet_credit(),
    z.card.get_all_child_cards(),
    z.family.get_my_family_relations(),
)
```

### ۵) فراخوانی مسیر دلخواه

اگر اندپوینتی خارج از لیست بود:

```python
await z.call("POST", "/api/SomeController/SomeAction", json={...})
```

### ۶) مدیریت خطا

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

## 🔐 رمزنگاری

برخی اندپوینت‌ها (مثل `Encryption/Encrypt` و `Device/Handshake`) از یک لایهٔ رمزنگاری
`AES` در سطح payload استفاده می‌کنند. این کتابخانه همان الگوریتم را بازسازی کرده است:

```python
from zypodbank import crypto

enc = crypto.encrypt("متن محرمانه")
dec = crypto.decrypt(enc)
```

برای ارسال بدنهٔ رمز‌شده روی هر اندپوینت کافی است `encrypt=True` بدهید:

```python
await z.encryption.encrypt(json={"value": "..."}, encrypt=True)
```

> **یادداشت امنیتی:** کلید این لایه در خود اپ ایستا و قابل‌پیش‌بینی است (از تاریخ روز ساخته
> می‌شود) و در حالت `ECB` کار می‌کند. این ضعفِ خودِ اپ است؛ امنیت واقعی به TLS متکی است.
> برای کار این بخش بستهٔ `pycryptodome` لازم است (`pip install "zypodbank[crypto]"`).

<br/>

## 🗂 اندپوینت‌ها

فهرست کامل متدها و مسیرها در [`docs/ENDPOINTS.md`](docs/ENDPOINTS.md) است. نمونه‌ای از کنترلرها:

| کنترلر | namespace | کاربرد |
|---|---|---|
| Account | `z.account` | پروفایل، ورود، OTP، توکن |
| Wallet | `z.wallet` | کیف‌پول و موجودی |
| Card | `z.card` | صدور و مدیریت زی‌کارت |
| Family | `z.family` | فرزندان و روابط خانوادگی |
| Piggy | `z.piggy` | قلک کودک |
| Loan | `z.loan` | وام و اقساط |
| ShopCenter | `z.shop_center` | فروشگاه و خرید |
| BaseInfo | `z.base_info` | اطلاعات پایه، بنر، سؤالات متداول |

<br/>

## 🧪 تست

```bash
pip install -e ".[dev]"
pytest -q
```

<br/>

## 🤝 مشارکت

Pull Request و Issue خوش‌آمد است. لطفاً تغییرات را همراه با تست بفرستید.

## 📄 مجوز

این پروژه تحت مجوز [MIT](LICENSE) منتشر شده است.

<div align="center">
<sub>ساخته‌شده با ❤️ برای جامعهٔ توسعه‌دهندگان ایرانی</sub>
</div>
