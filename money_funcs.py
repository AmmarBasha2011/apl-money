"""مولّد تلقائياً — مكتبة money لـ APL.

مكتبة money للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية money، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONEY_FUNCS = {
    "موني_موني_X_موني": "money.money.XMoney",
    "موني_موني_موني": "money.money.Money",
    "موني_موني_موني_إلى": "money.money.Money.to",
    "موني_موني_موني_فورمات": "money.money.Money.format",
    "موني_موني_موني_لودس": "money.money.Money.loads",
    "موني_يكستشانج_باكيند_أساس": "money.exchange.BackendBase",
    "موني_يكستشانج_باكيند_أساس_كوتاتيون": "money.exchange.BackendBase.quotation",
    "موني_يكستشانج_باكيند_أساس_معدل": "money.exchange.BackendBase.rate",
    "موني_يكستشانج_سيمبل_باكيند": "money.exchange.SimpleBackend",
    "موني_يكستشانج_سيمبل_باكيند_سيترات": "money.exchange.SimpleBackend.setrate",
    "موني_يكستشانج_سيمبل_باكيند_كوتاتيون": "money.exchange.SimpleBackend.quotation",
    "موني_يكستشانج_سيمبل_باكيند_معدل": "money.exchange.SimpleBackend.rate",
    "موني_يكستشانج_يكستشانج_راتيس": "money.exchange.ExchangeRates",
    "موني_يكستشانج_يكستشانج_راتيس_كوتاتيون": "money.exchange.ExchangeRates.quotation",
    "موني_يكستشانج_يكستشانج_راتيس_معدل": "money.exchange.ExchangeRates.rate",
    "موني_يكستشانج_يكستشانج_راتيس_ونينستال": "money.exchange.ExchangeRates.uninstall",
    "موني_يكستشانج_يكستشانج_راتيس_ينستال": "money.exchange.ExchangeRates.install",
    "موني_يكسيبتيونس_كورينسي_ميسماتش": "money.exceptions.CurrencyMismatch",
    "موني_يكسيبتيونس_موني_استثناء": "money.exceptions.MoneyException",
    "موني_يكسيبتيونس_يكستشانج_باكيند_نوت_ينستاليد": "money.exceptions.ExchangeBackendNotInstalled",
    "موني_يكسيبتيونس_يكستشانج_خطأ": "money.exceptions.ExchangeError",
    "موني_يكسيبتيونس_يكستشانج_معدل_نوت_فاوند": "money.exceptions.ExchangeRateNotFound",
    "موني_يكسيبتيونس_ينفاليد_وبيراند_نوع": "money.exceptions.InvalidOperandType",
}

MONEY_CONSTS = {
    "موني_موني_BABEL_افيلابل": "money.money.BABEL_AVAILABLE",
    "موني_موني_LC_نوميريك": "money.money.LC_NUMERIC",
}

IMPORT_MODULES = ['money', 'money.exceptions', 'money.exchange', 'money.money']
IMPORT_CHECK = r"(?<![\w.])(?:money)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONEY_HELP = [
    "# money - مكتبة money للغة APL",
]

_MONEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _money_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONEY_CONSTS:
        return MONEY_CONSTS[word]
    if word in MONEY_FUNCS:
        return MONEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONEY_TOKEN.sub(_money_replace, text)
