"""مولّد تلقائياً — مكتبة asyncio_pool لـ APL.

مكتبة asyncio_pool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncio_pool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCIO_POOL_FUNCS = {
    "اسينسيو_بول_أساس_بول_أساس_يو_بول": "asyncio_pool.base_pool.BaseAioPool",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_اربط": "asyncio_pool.base_pool.BaseAioPool.join",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_سباون": "asyncio_pool.base_pool.BaseAioPool.spawn",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_سباون_ن": "asyncio_pool.base_pool.BaseAioPool.spawn_n",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_طبّق": "asyncio_pool.base_pool.BaseAioPool.map",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_طبّق_ن": "asyncio_pool.base_pool.BaseAioPool.map_n",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_كانسيل": "asyncio_pool.base_pool.BaseAioPool.cancel",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_يتيرماب": "asyncio_pool.base_pool.BaseAioPool.itermap",
    "اسينسيو_بول_أساس_بول_أساس_يو_بول_يكسيك": "asyncio_pool.base_pool.BaseAioPool.exec",
    "اسينسيو_بول_ريسولتس_جيتريس": "asyncio_pool.results.getres",
    "اسينسيو_بول_ريسولتس_جيتريس_دونت": "asyncio_pool.results.getres.dont",
    "اسينسيو_بول_ريسولتس_نتيجة_نوريس": "asyncio_pool.results.result_noraise",
    "اسينسيو_بول_مكس_اسينسيتير_مكس_اسينك_تكرار_بول": "asyncio_pool.mx_asynciter.MxAsyncIterPool",
    "اسينسيو_بول_مكس_اسينسيتير_مكس_اسينك_تكرار_بول_يتيرماب": "asyncio_pool.mx_asynciter.MxAsyncIterPool.itermap",
    "اسينسيو_بول_مكس_اسينسيتير_يتيرويت": "asyncio_pool.mx_asynciter.iterwait",
    "اسينسيو_بول_مكس_اسينكجين_مكس_اسينك_جين_بول": "asyncio_pool.mx_asyncgen.MxAsyncGenPool",
    "اسينسيو_بول_مكس_اسينكجين_مكس_اسينك_جين_بول_يتيرماب": "asyncio_pool.mx_asyncgen.MxAsyncGenPool.itermap",
    "اسينسيو_بول_مكس_اسينكجين_يتيرويت": "asyncio_pool.mx_asyncgen.iterwait",
    "اسينسيو_بول_يو_بول": "asyncio_pool.AioPool",
}

ASYNCIO_POOL_CONSTS = {
}

IMPORT_MODULES = ['asyncio_pool', 'asyncio_pool.base_pool', 'asyncio_pool.mx_asyncgen', 'asyncio_pool.mx_asynciter', 'asyncio_pool.results']
IMPORT_CHECK = r"(?<![\w.])(?:asyncio_pool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCIO_POOL_HELP = [
    "# asyncio_pool - مكتبة asyncio_pool للغة APL",
]

_ASYNCIO_POOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncio_pool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCIO_POOL_CONSTS:
        return ASYNCIO_POOL_CONSTS[word]
    if word in ASYNCIO_POOL_FUNCS:
        return ASYNCIO_POOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCIO_POOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCIO_POOL_TOKEN.sub(_asyncio_pool_replace, text)
