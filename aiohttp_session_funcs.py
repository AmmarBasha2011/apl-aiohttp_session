"""مولّد تلقائياً — مكتبة aiohttp_session لـ APL.

مكتبة aiohttp_session للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiohttp_session، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOHTTP_SESSION_FUNCS = {
    "يوهتب_سيسيون_جديد_سيسيون": "aiohttp_session.new_session",
    "يوهتب_سيسيون_جلب_سيسيون": "aiohttp_session.get_session",
    "يوهتب_سيسيون_ريديس_ستوراج_ريديس_ستوراج": "aiohttp_session.redis_storage.RedisStorage",
    "يوهتب_سيسيون_ريديس_ستوراج_ريديس_ستوراج_حمّل_سيسيون": "aiohttp_session.redis_storage.RedisStorage.load_session",
    "يوهتب_سيسيون_ريديس_ستوراج_ريديس_ستوراج_ساف_سيسيون": "aiohttp_session.redis_storage.RedisStorage.save_session",
    "يوهتب_سيسيون_سيتوب": "aiohttp_session.setup",
    "يوهتب_سيسيون_سيسيون": "aiohttp_session.Session",
    "يوهتب_سيسيون_سيسيون_بيانات": "aiohttp_session.SessionData",
    "يوهتب_سيسيون_سيسيون_تشانجيد": "aiohttp_session.Session.changed",
    "يوهتب_سيسيون_سيسيون_ضبط_جديد_يدينتيتي": "aiohttp_session.Session.set_new_identity",
    "يوهتب_سيسيون_سيسيون_ميدليوار": "aiohttp_session.session_middleware",
    "يوهتب_سيسيون_سيسيون_ينفاليدات": "aiohttp_session.Session.invalidate",
    "يوهتب_سيسيون_سيمبل_كوكي_ستوراج": "aiohttp_session.SimpleCookieStorage",
    "يوهتب_سيسيون_سيمبل_كوكي_ستوراج_حمّل_سيسيون": "aiohttp_session.SimpleCookieStorage.load_session",
    "يوهتب_سيسيون_سيمبل_كوكي_ستوراج_ساف_سيسيون": "aiohttp_session.SimpleCookieStorage.save_session",
    "يوهتب_سيسيون_كوكي_ستوراج_ينكريبتيد_كوكي_ستوراج": "aiohttp_session.cookie_storage.EncryptedCookieStorage",
    "يوهتب_سيسيون_كوكي_ستوراج_ينكريبتيد_كوكي_ستوراج_حمّل_سيسيون": "aiohttp_session.cookie_storage.EncryptedCookieStorage.load_session",
    "يوهتب_سيسيون_كوكي_ستوراج_ينكريبتيد_كوكي_ستوراج_ساف_سيسيون": "aiohttp_session.cookie_storage.EncryptedCookieStorage.save_session",
    "يوهتب_سيسيون_مجرد_ستوراج": "aiohttp_session.AbstractStorage",
    "يوهتب_سيسيون_مجرد_ستوراج_جديد_سيسيون": "aiohttp_session.AbstractStorage.new_session",
    "يوهتب_سيسيون_مجرد_ستوراج_حمّل_سيسيون": "aiohttp_session.AbstractStorage.load_session",
    "يوهتب_سيسيون_مجرد_ستوراج_حمّل_كوكي": "aiohttp_session.AbstractStorage.load_cookie",
    "يوهتب_سيسيون_مجرد_ستوراج_ساف_سيسيون": "aiohttp_session.AbstractStorage.save_session",
    "يوهتب_سيسيون_مجرد_ستوراج_ساف_كوكي": "aiohttp_session.AbstractStorage.save_cookie",
    "يوهتب_سيسيون_ناكل_ستوراج_نا_كل_كوكي_ستوراج": "aiohttp_session.nacl_storage.NaClCookieStorage",
    "يوهتب_سيسيون_ناكل_ستوراج_نا_كل_كوكي_ستوراج_حمّل_سيسيون": "aiohttp_session.nacl_storage.NaClCookieStorage.load_session",
    "يوهتب_سيسيون_ناكل_ستوراج_نا_كل_كوكي_ستوراج_ساف_سيسيون": "aiohttp_session.nacl_storage.NaClCookieStorage.save_session",
    "يوهتب_سيسيون_ناكل_ستوراج_نا_كل_كوكي_ستوراج_يمبتي_سيسيون": "aiohttp_session.nacl_storage.NaClCookieStorage.empty_session",
}

AIOHTTP_SESSION_CONSTS = {
    "يوهتب_سيسيون_ستوراج_KEY": "aiohttp_session.STORAGE_KEY",
    "يوهتب_سيسيون_سيسيون_KEY": "aiohttp_session.SESSION_KEY",
}

IMPORT_MODULES = ['aiohttp_session', 'aiohttp_session.cookie_storage', 'aiohttp_session.nacl_storage', 'aiohttp_session.redis_storage']
IMPORT_CHECK = r"(?<![\w.])(?:aiohttp_session)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOHTTP_SESSION_HELP = [
    "# aiohttp_session - مكتبة aiohttp_session للغة APL",
]

_AIOHTTP_SESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiohttp_session_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOHTTP_SESSION_CONSTS:
        return AIOHTTP_SESSION_CONSTS[word]
    if word in AIOHTTP_SESSION_FUNCS:
        return AIOHTTP_SESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOHTTP_SESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOHTTP_SESSION_TOKEN.sub(_aiohttp_session_replace, text)
