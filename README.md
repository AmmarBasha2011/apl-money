Last updated: 2026-12-07

# مكتبة money للغة APL

مكتبة money للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `money`.

## التثبيت

```
عمار مكتبة تحميل money
```

أو من داخل مشروعك:

```apl
استورد money
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `money`، فلازم تكون متسطبة:

```
pip install money
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موني_موني_X_موني` | `money.money.XMoney` | دالة |
| `موني_موني_موني` | `money.money.Money` | دالة |
| `موني_موني_موني_إلى` | `money.money.Money.to` | دالة |
| `موني_موني_موني_فورمات` | `money.money.Money.format` | دالة |
| `موني_موني_موني_لودس` | `money.money.Money.loads` | دالة |
| `موني_يكستشانج_باكيند_أساس` | `money.exchange.BackendBase` | دالة |
| `موني_يكستشانج_باكيند_أساس_كوتاتيون` | `money.exchange.BackendBase.quotation` | دالة |
| `موني_يكستشانج_باكيند_أساس_معدل` | `money.exchange.BackendBase.rate` | دالة |
| `موني_يكستشانج_سيمبل_باكيند` | `money.exchange.SimpleBackend` | دالة |
| `موني_يكستشانج_سيمبل_باكيند_سيترات` | `money.exchange.SimpleBackend.setrate` | دالة |
| `موني_يكستشانج_سيمبل_باكيند_كوتاتيون` | `money.exchange.SimpleBackend.quotation` | دالة |
| `موني_يكستشانج_سيمبل_باكيند_معدل` | `money.exchange.SimpleBackend.rate` | دالة |
| `موني_يكستشانج_يكستشانج_راتيس` | `money.exchange.ExchangeRates` | دالة |
| `موني_يكستشانج_يكستشانج_راتيس_كوتاتيون` | `money.exchange.ExchangeRates.quotation` | دالة |
| `موني_يكستشانج_يكستشانج_راتيس_معدل` | `money.exchange.ExchangeRates.rate` | دالة |
| `موني_يكستشانج_يكستشانج_راتيس_ونينستال` | `money.exchange.ExchangeRates.uninstall` | دالة |
| `موني_يكستشانج_يكستشانج_راتيس_ينستال` | `money.exchange.ExchangeRates.install` | دالة |
| `موني_يكسيبتيونس_كورينسي_ميسماتش` | `money.exceptions.CurrencyMismatch` | دالة |
| `موني_يكسيبتيونس_موني_استثناء` | `money.exceptions.MoneyException` | دالة |
| `موني_يكسيبتيونس_يكستشانج_باكيند_نوت_ينستاليد` | `money.exceptions.ExchangeBackendNotInstalled` | دالة |
| `موني_يكسيبتيونس_يكستشانج_خطأ` | `money.exceptions.ExchangeError` | دالة |
| `موني_يكسيبتيونس_يكستشانج_معدل_نوت_فاوند` | `money.exceptions.ExchangeRateNotFound` | دالة |
| `موني_يكسيبتيونس_ينفاليد_وبيراند_نوع` | `money.exceptions.InvalidOperandType` | دالة |
| `موني_موني_BABEL_افيلابل` | `money.money.BABEL_AVAILABLE` | ثابت |
| `موني_موني_LC_نوميريك` | `money.money.LC_NUMERIC` | ثابت |
