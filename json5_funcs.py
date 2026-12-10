"""مولّد تلقائياً — مكتبة json5 لـ APL.

مكتبة json5 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json5، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON5_FUNCS = {
    "جسون_5_بارسير_بارسير": "json5.parser.Parser",
    "جسون_5_بارسير_بارسير_بارس": "json5.parser.Parser.parse",
    "جسون_5_تول_مين": "json5.tool.main",
    "جسون_5_ليب_JSON_5_ينكودير": "json5.lib.JSON5Encoder",
    "جسون_5_ليب_JSON_5_ينكودير_افتراضي": "json5.lib.JSON5Encoder.default",
    "جسون_5_ليب_JSON_5_ينكودير_هل_ريسيرفيد_كلمة": "json5.lib.JSON5Encoder.is_reserved_word",
    "جسون_5_ليب_JSON_5_ينكودير_هل_يدينتيفير": "json5.lib.JSON5Encoder.is_identifier",
    "جسون_5_ليب_JSON_5_ينكودير_ينكود": "json5.lib.JSON5Encoder.encode",
    "جسون_5_ليب_بارس": "json5.lib.parse",
    "جسون_5_ليب_حمّل": "json5.lib.load",
    "جسون_5_ليب_دومبس": "json5.lib.dumps",
    "جسون_5_ليب_فرّغ": "json5.lib.dump",
    "جسون_5_ليب_كوت_ستيل": "json5.lib.QuoteStyle",
    "جسون_5_ليب_لودس": "json5.lib.loads",
    "جسون_5_هوست_هوست": "json5.host.Host",
    "جسون_5_هوست_هوست_اربط": "json5.host.Host.join",
    "جسون_5_هوست_هوست_اقرأ_نص_ملف": "json5.host.Host.read_text_file",
    "جسون_5_هوست_هوست_اكتب_نص_ملف": "json5.host.Host.write_text_file",
    "جسون_5_هوست_هوست_برينت": "json5.host.Host.print",
    "جسون_5_هوست_هوست_تشدير": "json5.host.Host.chdir",
    "جسون_5_هوست_هوست_جيتكود": "json5.host.Host.getcwd",
    "جسون_5_هوست_هوست_رمتري": "json5.host.Host.rmtree",
    "جسون_5_هوست_هوست_مكدتيمب": "json5.host.Host.mkdtemp",
}

JSON5_CONSTS = {
    "جسون_5_فيرسيون": "json5.VERSION",
    "جسون_5_فيرسيون_فيرسيون": "json5.version.VERSION",
}

IMPORT_MODULES = ['json5', 'json5.host', 'json5.lib', 'json5.parser', 'json5.tool', 'json5.version']
IMPORT_CHECK = r"(?<![\w.])(?:json5)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON5_HELP = [
    "# json5 - مكتبة json5 للغة APL",
]

_JSON5_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json5_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON5_CONSTS:
        return JSON5_CONSTS[word]
    if word in JSON5_FUNCS:
        return JSON5_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON5_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON5_TOKEN.sub(_json5_replace, text)
