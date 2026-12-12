"""مولّد تلقائياً — مكتبة pandocfilters لـ APL.

مكتبة pandocfilters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandocfilters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDOCFILTERS_FUNCS = {
    "باندوكفيلتيرس_إلى_JSON_صفّي": "pandocfilters.toJSONFilter",
    "باندوكفيلتيرس_إلى_JSON_فيلتيرس": "pandocfilters.toJSONFilters",
    "باندوكفيلتيرس_ابلي_JSON_فيلتيرس": "pandocfilters.applyJSONFilters",
    "باندوكفيلتيرس_اتريبوتيس": "pandocfilters.attributes",
    "باندوكفيلتيرس_جلب_فيلينام_4_كود": "pandocfilters.get_filename4code",
    "باندوكفيلتيرس_جلب_قيمة": "pandocfilters.get_value",
    "باندوكفيلتيرس_جلب_كابتيون": "pandocfilters.get_caption",
    "باندوكفيلتيرس_جلب_يكستينسيون": "pandocfilters.get_extension",
    "باندوكفيلتيرس_سترينجيفي": "pandocfilters.stringify",
    "باندوكفيلتيرس_والك": "pandocfilters.walk",
    "باندوكفيلتيرس_يلت": "pandocfilters.elt",
}

PANDOCFILTERS_CONSTS = {
}

IMPORT_MODULES = ['pandocfilters']
IMPORT_CHECK = r"(?<![\w.])(?:pandocfilters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDOCFILTERS_HELP = [
    "# pandocfilters - مكتبة pandocfilters للغة APL",
]

_PANDOCFILTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandocfilters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDOCFILTERS_CONSTS:
        return PANDOCFILTERS_CONSTS[word]
    if word in PANDOCFILTERS_FUNCS:
        return PANDOCFILTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDOCFILTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDOCFILTERS_TOKEN.sub(_pandocfilters_replace, text)
