"""مولّد تلقائياً — مكتبة esp_bool_parser لـ APL.

مكتبة esp_bool_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esp_bool_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESP_BOOL_PARSER_FUNCS = {
    "يسب_منطقي_بارسير_سوك_هيدير_بارس_ديفين": "esp_bool_parser.soc_header.parse_define",
    "يسب_منطقي_بارسير_سوك_هيدير_جلب_ديفينيس": "esp_bool_parser.soc_header.get_defines",
    "يسب_منطقي_بارسير_سوك_هيدير_سوك_هيدير": "esp_bool_parser.soc_header.SocHeader",
    "يسب_منطقي_بارسير_منطقي_بارسير_بارس_منطقي_يكسبر": "esp_bool_parser.bool_parser.parse_bool_expr",
    "يسب_منطقي_بارسير_منطقي_بارسير_تشيب_اتر": "esp_bool_parser.bool_parser.ChipAttr",
    "يسب_منطقي_بارسير_منطقي_بارسير_تشيب_اتر_جلب_قيمة": "esp_bool_parser.bool_parser.ChipAttr.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_ريجيستير_اديتيون_اتريبوت": "esp_bool_parser.bool_parser.register_addition_attribute",
    "يسب_منطقي_بارسير_منطقي_بارسير_ستمت": "esp_bool_parser.bool_parser.Stmt",
    "يسب_منطقي_بارسير_منطقي_بارسير_ستمت_جلب_قيمة": "esp_bool_parser.bool_parser.Stmt.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_قائمة": "esp_bool_parser.bool_parser.List_",
    "يسب_منطقي_بارسير_منطقي_بارسير_قائمة_جلب_قيمة": "esp_bool_parser.bool_parser.List_.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_اند": "esp_bool_parser.bool_parser.BoolAnd",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_اند_جلب_قيمة": "esp_bool_parser.bool_parser.BoolAnd.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ستمت": "esp_bool_parser.bool_parser.BoolStmt",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ستمت_جلب_قيمة": "esp_bool_parser.bool_parser.BoolStmt.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ور": "esp_bool_parser.bool_parser.BoolOr",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ور_جلب_قيمة": "esp_bool_parser.bool_parser.BoolOr.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_منطقي_يكسبر": "esp_bool_parser.bool_parser.BoolExpr",
    "يسب_منطقي_بارسير_منطقي_بارسير_نص": "esp_bool_parser.bool_parser.String",
    "يسب_منطقي_بارسير_منطقي_بارسير_نص_جلب_قيمة": "esp_bool_parser.bool_parser.String.get_value",
    "يسب_منطقي_بارسير_منطقي_بارسير_ينتيجير": "esp_bool_parser.bool_parser.Integer",
    "يسب_منطقي_بارسير_منطقي_بارسير_ينتيجير_جلب_قيمة": "esp_bool_parser.bool_parser.Integer.get_value",
    "يسب_منطقي_بارسير_وتيلس_إلى_فيرسيون": "esp_bool_parser.utils.to_version",
    "يسب_منطقي_بارسير_وتيلس_ب_بارس_نص": "esp_bool_parser.utils.pp_parse_string",
    "يسب_منطقي_بارسير_وتيلس_ب_ضبط_بارس_اكتيون": "esp_bool_parser.utils.pp_set_parse_action",
    "يسب_منطقي_بارسير_وتيلس_كسول_حمّل": "esp_bool_parser.utils.lazy_load",
    "يسب_منطقي_بارسير_وتيلس_ينفاليد_يف_كلاوس": "esp_bool_parser.utils.InvalidIfClause",
    "يسب_منطقي_بارسير_وتيلس_ينفاليد_ينبوت": "esp_bool_parser.utils.InvalidInput",
}

ESP_BOOL_PARSER_CONSTS = {
    "يسب_منطقي_بارسير_سوك_هيدير_IDF_PATH": "esp_bool_parser.soc_header.IDF_PATH",
    "يسب_منطقي_بارسير_سوك_هيدير_سوك_هيدير_CAPS_هيدير_فيليباتيرن": "esp_bool_parser.soc_header.SocHeader.CAPS_HEADER_FILEPATTERN",
    "يسب_منطقي_بارسير_كونستانتس_IDF_PATH": "esp_bool_parser.constants.IDF_PATH",
    "يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_MAJOR": "esp_bool_parser.constants.IDF_VERSION_MAJOR",
    "يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_MINOR": "esp_bool_parser.constants.IDF_VERSION_MINOR",
    "يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_PATCH": "esp_bool_parser.constants.IDF_VERSION_PATCH",
}

IMPORT_MODULES = ['esp_bool_parser', 'esp_bool_parser.bool_parser', 'esp_bool_parser.constants', 'esp_bool_parser.soc_header', 'esp_bool_parser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:esp_bool_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESP_BOOL_PARSER_HELP = [
    "# esp_bool_parser - مكتبة esp_bool_parser للغة APL",
]

_ESP_BOOL_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esp_bool_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESP_BOOL_PARSER_CONSTS:
        return ESP_BOOL_PARSER_CONSTS[word]
    if word in ESP_BOOL_PARSER_FUNCS:
        return ESP_BOOL_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESP_BOOL_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESP_BOOL_PARSER_TOKEN.sub(_esp_bool_parser_replace, text)
