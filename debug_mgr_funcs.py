"""مولّد تلقائياً — مكتبة debug_mgr لـ APL.

مكتبة debug_mgr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية debug_mgr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEBUG_MGR_FUNCS = {
    "ديبوج_مجر_بكج_معلومات": "debug_mgr.PkgInfo",
    "ديبوج_مجر_بكج_معلومات_جلب_ديبس": "debug_mgr.PkgInfo.getDeps",
    "ديبوج_مجر_بكج_معلومات_جلب_ليب_ديرس": "debug_mgr.PkgInfo.getLibDirs",
    "ديبوج_مجر_بكج_معلومات_جلب_ليبس": "debug_mgr.PkgInfo.getLibs",
    "ديبوج_مجر_بكج_معلومات_جلب_ينك_ديرس": "debug_mgr.PkgInfo.getIncDirs",
    "ديبوج_مجر_جلب_ديبس": "debug_mgr.get_deps",
    "ديبوج_مجر_جلب_ليبديرس": "debug_mgr.get_libdirs",
    "ديبوج_مجر_جلب_ليبس": "debug_mgr.get_libs",
    "ديبوج_مجر_جلب_ينكديرس": "debug_mgr.get_incdirs",
    "ديبوج_مجر_كور_ديبوج_مجر": "debug_mgr.core.DebugMgr",
    "ديبوج_مجر_كور_ديبوج_مجر_ينابل": "debug_mgr.core.DebugMgr.enable",
    "ديبوج_مجر_كور_فاكتوري": "debug_mgr.core.Factory",
    "ديبوج_مجر_كور_فاكتوري_جلب_ديبوج_مجر": "debug_mgr.core.Factory.getDebugMgr",
    "ديبوج_مجر_كور_فاكتوري_ينست": "debug_mgr.core.Factory.inst",
}

DEBUG_MGR_CONSTS = {
}

IMPORT_MODULES = ['debug_mgr', 'debug_mgr.core']
IMPORT_CHECK = r"(?<![\w.])(?:debug_mgr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEBUG_MGR_HELP = [
    "# debug_mgr - مكتبة debug_mgr للغة APL",
]

_DEBUG_MGR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _debug_mgr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEBUG_MGR_CONSTS:
        return DEBUG_MGR_CONSTS[word]
    if word in DEBUG_MGR_FUNCS:
        return DEBUG_MGR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEBUG_MGR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEBUG_MGR_TOKEN.sub(_debug_mgr_replace, text)
