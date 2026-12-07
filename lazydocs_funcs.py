"""مولّد تلقائياً — مكتبة lazydocs لـ APL.

مكتبة lazydocs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lazydocs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAZYDOCS_FUNCS = {
    "لازيدوكس_جينيراتيون_إلى_مد_ملف": "lazydocs.generation.to_md_file",
    "لازيدوكس_جينيراتيون_جينيرات_دوكس": "lazydocs.generation.generate_docs",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور": "lazydocs.generation.MarkdownGenerator",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور_فونك_2_مد": "lazydocs.generation.MarkdownGenerator.func2md",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور_كلاس_2_مد": "lazydocs.generation.MarkdownGenerator.class2md",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور_مودول_2_مد": "lazydocs.generation.MarkdownGenerator.module2md",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور_وفيرفيو_2_مد": "lazydocs.generation.MarkdownGenerator.overview2md",
    "لازيدوكس_جينيراتيون_ماركدون_جينيراتور_يمبورت_2_مد": "lazydocs.generation.MarkdownGenerator.import2md",
}

LAZYDOCS_CONSTS = {
}

IMPORT_MODULES = ['lazydocs', 'lazydocs.generation']
IMPORT_CHECK = r"(?<![\w.])(?:lazydocs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZYDOCS_HELP = [
    "# lazydocs - مكتبة lazydocs للغة APL",
]

_LAZYDOCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lazydocs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAZYDOCS_CONSTS:
        return LAZYDOCS_CONSTS[word]
    if word in LAZYDOCS_FUNCS:
        return LAZYDOCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAZYDOCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAZYDOCS_TOKEN.sub(_lazydocs_replace, text)
