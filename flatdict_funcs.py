"""مولّد تلقائياً — مكتبة flatdict لـ APL.

مكتبة flatdict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flatdict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLATDICT_FUNCS = {
    "فلاتديكت_فلات_قاموس": "flatdict.FlatDict",
    "فلاتديكت_فلات_قاموس_اس_قاموس": "flatdict.FlatDict.as_dict",
    "فلاتديكت_فلات_قاموس_اسحب": "flatdict.FlatDict.pop",
    "فلاتديكت_فلات_قاموس_امسح": "flatdict.FlatDict.clear",
    "فلاتديكت_فلات_قاموس_انسخ": "flatdict.FlatDict.copy",
    "فلاتديكت_فلات_قاموس_جلب": "flatdict.FlatDict.get",
    "فلاتديكت_فلات_قاموس_حدّث": "flatdict.FlatDict.update",
    "فلاتديكت_فلات_قاموس_ضبط_افتراضي": "flatdict.FlatDict.setdefault",
    "فلاتديكت_فلات_قاموس_ضبط_ديليميتير": "flatdict.FlatDict.set_delimiter",
    "فلاتديكت_فلات_قاموس_عناصر": "flatdict.FlatDict.items",
    "فلاتديكت_فلات_قاموس_قيم": "flatdict.FlatDict.values",
    "فلاتديكت_فلات_قاموس_مفاتيح": "flatdict.FlatDict.keys",
    "فلاتديكت_فلات_قاموس_يتيرفالويس": "flatdict.FlatDict.itervalues",
    "فلاتديكت_فلات_قاموس_يتيركيس": "flatdict.FlatDict.iterkeys",
    "فلاتديكت_فلات_قاموس_يتيريتيمس": "flatdict.FlatDict.iteritems",
    "فلاتديكت_فلاتير_قاموس": "flatdict.FlatterDict",
    "فلاتديكت_فلاتير_قاموس_اس_قاموس": "flatdict.FlatterDict.as_dict",
}

FLATDICT_CONSTS = {
}

IMPORT_MODULES = ['flatdict']
IMPORT_CHECK = r"(?<![\w.])(?:flatdict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLATDICT_HELP = [
    "# flatdict - مكتبة flatdict للغة APL",
]

_FLATDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flatdict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLATDICT_CONSTS:
        return FLATDICT_CONSTS[word]
    if word in FLATDICT_FUNCS:
        return FLATDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLATDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLATDICT_TOKEN.sub(_flatdict_replace, text)
