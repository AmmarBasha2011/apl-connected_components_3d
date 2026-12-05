"""مولّد تلقائياً — مكتبة connected_components_3d لـ APL.

مكتبة cc3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cc3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONNECTED_COMPONENTS_3D_FUNCS = {
    "ك_3_د_أنواع_إحصاءات_سليسيس_قاموس": "cc3d.types.StatisticsSlicesDict",
    "ك_3_د_أنواع_إحصاءات_قاموس": "cc3d.types.StatisticsDict",
    "ك_3_د_دوست": "cc3d.dust",
    "ك_3_د_ديسجوينت_ضبط": "cc3d.DisjointSet",
    "ك_3_د_ديسجوينت_ضبط_اتحاد": "cc3d.DisjointSet.union",
    "ك_3_د_ديسجوينت_ضبط_جد": "cc3d.DisjointSet.find",
    "ك_3_د_ديسجوينت_ضبط_ماكيسيت": "cc3d.DisjointSet.makeset",
    "ك_3_د_فاستك_3_د_ديمينسيون_خطأ": "cc3d.fastcc3d.DimensionError",
    "ك_3_د_كونيكتيد_كومبونينتس_ستاك": "cc3d.connected_components_stack",
    "ك_3_د_لارجيست_ك": "cc3d.largest_k",
}

CONNECTED_COMPONENTS_3D_CONSTS = {
    "ك_3_د_TYPE_تشيكينج": "cc3d.TYPE_CHECKING",
}

IMPORT_MODULES = ['cc3d', 'cc3d.fastcc3d', 'cc3d.types']
IMPORT_CHECK = r"(?<![\w.])(?:cc3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONNECTED_COMPONENTS_3D_HELP = [
    "# connected_components_3d - مكتبة cc3d للغة APL",
]

_CONNECTED_COMPONENTS_3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _connected_components_3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONNECTED_COMPONENTS_3D_CONSTS:
        return CONNECTED_COMPONENTS_3D_CONSTS[word]
    if word in CONNECTED_COMPONENTS_3D_FUNCS:
        return CONNECTED_COMPONENTS_3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONNECTED_COMPONENTS_3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONNECTED_COMPONENTS_3D_TOKEN.sub(_connected_components_3d_replace, text)
