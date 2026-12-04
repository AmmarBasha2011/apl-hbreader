"""مولّد تلقائياً — مكتبة hbreader لـ APL.

مكتبة hbreader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hbreader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HBREADER_FUNCS = {
    "هبريدير_HB_نوع": "hbreader.HBType",
    "هبريدير_افتراضي_نص_تيستير": "hbreader.default_str_tester",
    "هبريدير_باثيليزير": "hbreader.Pathilizer",
    "هبريدير_ديتيكت_نوع": "hbreader.detect_type",
    "هبريدير_ملف_معلومات": "hbreader.FileInfo",
    "هبريدير_ملف_معلومات_امسح": "hbreader.FileInfo.clear",
    "هبريدير_هبريد": "hbreader.hbread",
    "هبريدير_هبوبين": "hbreader.hbopen",
}

HBREADER_CONSTS = {
}

IMPORT_MODULES = ['hbreader']
IMPORT_CHECK = r"(?<![\w.])(?:hbreader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HBREADER_HELP = [
    "# hbreader - مكتبة hbreader للغة APL",
]

_HBREADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hbreader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HBREADER_CONSTS:
        return HBREADER_CONSTS[word]
    if word in HBREADER_FUNCS:
        return HBREADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HBREADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HBREADER_TOKEN.sub(_hbreader_replace, text)
