"""مولّد تلقائياً — مكتبة prettydiff لـ APL.

مكتبة prettydiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prettydiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTYDIFF_FUNCS = {
    "بريتيديف_بريتيديف_انوتاتيد_سطر": "prettydiff.prettydiff.AnnotatedLine",
    "بريتيديف_بريتيديف_تشانج_يد": "prettydiff.prettydiff.ChangeId",
    "بريتيديف_بريتيديف_جزء": "prettydiff.prettydiff.Part",
    "بريتيديف_بريتيديف_جلب_انوتاتيد_أسطر_فروم_ديف": "prettydiff.prettydiff.get_annotated_lines_from_diff",
    "بريتيديف_بريتيديف_علم": "prettydiff.prettydiff.Flag",
    "بريتيديف_بريتيديف_كولورس": "prettydiff.prettydiff.Colors",
    "بريتيديف_تيرمينال_برينت_ديف": "prettydiff.terminal.print_diff",
    "بريتيديف_تيرمينال_ثيم": "prettydiff.terminal.Theme",
    "بريتيديف_ديف_وبج_ديف": "prettydiff.diff_obj.Diff",
    "بريتيديف_ديف_وبج_ديف_جسون": "prettydiff.diff_obj.diff_json",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس": "prettydiff.diff_obj.DiffJsonTestCase",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قائمة_حسب_يد": "prettydiff.diff_obj.DiffJsonTestCase.test_list_by_id",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قائمة_حسب_يد_اديد": "prettydiff.diff_obj.DiffJsonTestCase.test_list_by_id_added",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قائمة_حسب_يد_ريموفيد": "prettydiff.diff_obj.DiffJsonTestCase.test_list_by_id_removed",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قائمة_حسب_يد_ريموفيد_ين_ميدل": "prettydiff.diff_obj.DiffJsonTestCase.test_list_by_id_removed_in_middle",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_جديد_مفتاح": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_new_key",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_ريموفيد_مفتاح": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_removed_key",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_سيمبل": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_simple",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_قائمة_جديد_عنصر": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_list_new_item",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_قائمة_ريموفيد_عنصر": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_list_removed_item",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_نيستيد": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_nested",
    "بريتيديف_ديف_وبج_ديف_جسون_تيست_كاس_تيست_قاموس_نيستيد_قائمة": "prettydiff.diff_obj.DiffJsonTestCase.test_dict_nested_list",
    "بريتيديف_ديف_وبج_وميت": "prettydiff.diff_obj.omit",
    "بريتيديف_ديف_وبج_ونديفينيد_كلاس": "prettydiff.diff_obj.UNDEFINED_Class",
}

PRETTYDIFF_CONSTS = {
    "بريتيديف_بريتيديف_كولورس_BLUE": "prettydiff.prettydiff.Colors.BLUE",
    "بريتيديف_بريتيديف_كولورس_RED": "prettydiff.prettydiff.Colors.RED",
    "بريتيديف_بريتيديف_كولورس_RESET": "prettydiff.prettydiff.Colors.RESET",
    "بريتيديف_بريتيديف_يندينت": "prettydiff.prettydiff.INDENT",
}

IMPORT_MODULES = ['prettydiff', 'prettydiff.diff_obj', 'prettydiff.prettydiff', 'prettydiff.terminal']
IMPORT_CHECK = r"(?<![\w.])(?:prettydiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTYDIFF_HELP = [
    "# prettydiff - مكتبة prettydiff للغة APL",
]

_PRETTYDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prettydiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTYDIFF_CONSTS:
        return PRETTYDIFF_CONSTS[word]
    if word in PRETTYDIFF_FUNCS:
        return PRETTYDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTYDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTYDIFF_TOKEN.sub(_prettydiff_replace, text)
