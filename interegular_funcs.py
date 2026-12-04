"""مولّد تلقائياً — مكتبة interegular لـ APL.

مكتبة interegular للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية interegular، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTEREGULAR_FUNCS = {
    "ينتيريجولار_باتيرنس_RE_أعلام": "interegular.patterns.REFlags",
    "ينتيريجولار_باتيرنس_باتيرن": "interegular.patterns.Pattern",
    "ينتيريجولار_باتيرنس_باتيرن_إلى_فسم": "interegular.patterns.Pattern.to_fsm",
    "ينتيريجولار_باتيرنس_باتيرن_سيمبليفي": "interegular.patterns.Pattern.simplify",
    "ينتيريجولار_باتيرنس_باتيرن_ويث_أعلام": "interegular.patterns.Pattern.with_flags",
    "ينتيريجولار_باتيرنس_بارس_باتيرن": "interegular.patterns.parse_pattern",
    "ينتيريجولار_باتيرنس_ونسوبورتيد": "interegular.patterns.Unsupported",
    "ينتيريجولار_باتيرنس_ينفاليد_سينتاكس": "interegular.patterns.InvalidSyntax",
    "ينتيريجولار_فسم_FSM": "interegular.fsm.FSM",
    "ينتيريجولار_فسم_FSM_اتحاد": "interegular.fsm.FSM.union",
    "ينتيريجولار_فسم_FSM_اكسيبتس": "interegular.fsm.FSM.accepts",
    "ينتيريجولار_فسم_FSM_انسخ": "interegular.fsm.FSM.copy",
    "ينتيريجولار_فسم_FSM_تقاطع": "interegular.fsm.FSM.intersection",
    "ينتيريجولار_فسم_FSM_تيميس": "interegular.fsm.FSM.times",
    "ينتيريجولار_فسم_FSM_جزئية": "interegular.fsm.FSM.issubset",
    "ينتيريجولار_فسم_FSM_ديريف": "interegular.fsm.FSM.derive",
    "ينتيريجولار_فسم_FSM_ديفيرينت": "interegular.fsm.FSM.different",
    "ينتيريجولار_فسم_FSM_ريدوك": "interegular.fsm.FSM.reduce",
    "ينتيريجولار_فسم_FSM_ستار": "interegular.fsm.FSM.star",
    "ينتيريجولار_فسم_FSM_سترينجس": "interegular.fsm.FSM.strings",
    "ينتيريجولار_فسم_FSM_شاملة": "interegular.fsm.FSM.issuperset",
    "ينتيريجولار_فسم_FSM_فرق": "interegular.fsm.FSM.difference",
    "ينتيريجولار_فسم_FSM_كارديناليتي": "interegular.fsm.FSM.cardinality",
    "ينتيريجولار_فسم_FSM_كونكاتينات": "interegular.fsm.FSM.concatenate",
    "ينتيريجولار_فسم_FSM_متماثل_فرق": "interegular.fsm.FSM.symmetric_difference",
    "ينتيريجولار_فسم_FSM_معكوس": "interegular.fsm.FSM.reversed",
    "ينتيريجولار_فسم_FSM_يسبروبيرسوبسيت": "interegular.fsm.FSM.ispropersubset",
    "ينتيريجولار_فسم_FSM_يسبروبيرسوبيرسيت": "interegular.fsm.FSM.ispropersuperset",
    "ينتيريجولار_فسم_FSM_يسديسجوينت": "interegular.fsm.FSM.isdisjoint",
    "ينتيريجولار_فسم_FSM_يسليف": "interegular.fsm.FSM.islive",
    "ينتيريجولار_فسم_FSM_يفيريثينجبوت": "interegular.fsm.FSM.everythingbut",
    "ينتيريجولار_فسم_FSM_يكويفالينت": "interegular.fsm.FSM.equivalent",
    "ينتيريجولار_فسم_FSM_يمبتي": "interegular.fsm.FSM.empty",
    "ينتيريجولار_فسم_الفابيت": "interegular.fsm.Alphabet",
    "ينتيريجولار_فسم_الفابيت_اتحاد": "interegular.fsm.Alphabet.union",
    "ينتيريجولار_فسم_الفابيت_انسخ": "interegular.fsm.Alphabet.copy",
    "ينتيريجولار_فسم_الفابيت_فروم_جراوبس": "interegular.fsm.Alphabet.from_groups",
    "ينتيريجولار_فسم_الفابيت_ينتيرسيكت": "interegular.fsm.Alphabet.intersect",
    "ينتيريجولار_فسم_باراليل": "interegular.fsm.parallel",
    "ينتيريجولار_فسم_كراول": "interegular.fsm.crawl",
    "ينتيريجولار_فسم_كراول_هاش_نو_نتيجة": "interegular.fsm.crawl_hash_no_result",
    "ينتيريجولار_فسم_نول": "interegular.fsm.null",
    "ينتيريجولار_فسم_نيك_حرف_جمّع": "interegular.fsm.nice_char_group",
    "ينتيريجولار_فسم_وبليفيون_خطأ": "interegular.fsm.OblivionError",
    "ينتيريجولار_فسم_يبسيلون": "interegular.fsm.epsilon",
    "ينتيريجولار_كومبار_باتيرنس": "interegular.compare_patterns",
    "ينتيريجولار_كومبار_ريجيكسيس": "interegular.compare_regexes",
    "ينتيريجولار_كومباراتور_كومباراتور": "interegular.comparator.Comparator",
    "ينتيريجولار_كومباراتور_كومباراتور_تشيك": "interegular.comparator.Comparator.check",
    "ينتيريجولار_كومباراتور_كومباراتور_جلب_فسم": "interegular.comparator.Comparator.get_fsm",
    "ينتيريجولار_كومباراتور_كومباراتور_جلب_يكسامبل_وفيرلاب": "interegular.comparator.Comparator.get_example_overlap",
    "ينتيريجولار_كومباراتور_كومباراتور_عدد_ماركيد_أزواج": "interegular.comparator.Comparator.count_marked_pairs",
    "ينتيريجولار_كومباراتور_كومباراتور_فروم_ريجيكسيس": "interegular.comparator.Comparator.from_regexes",
    "ينتيريجولار_كومباراتور_كومباراتور_مارك": "interegular.comparator.Comparator.mark",
    "ينتيريجولار_كومباراتور_كومباراتور_هل_ماركيد": "interegular.comparator.Comparator.is_marked",
    "ينتيريجولار_كومباراتور_كومباراتور_يسديسجوينت": "interegular.comparator.Comparator.isdisjoint",
    "ينتيريجولار_كومباراتور_يكسامبل_كوليسيون": "interegular.comparator.ExampleCollision",
    "ينتيريجولار_كومباراتور_يكسامبل_كوليسيون_فورمات_مولتيلين": "interegular.comparator.ExampleCollision.format_multiline",
    "ينتيريجولار_وتيلس_سوفت_ريبر": "interegular.utils.soft_repr",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير": "interegular.utils.simple_parser.SimpleParser",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_أي": "interegular.utils.simple_parser.SimpleParser.any",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_أي_بوت": "interegular.utils.simple_parser.SimpleParser.any_but",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_اطّلع_ستاتيك": "interegular.utils.simple_parser.SimpleParser.peek_static",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_انيوف": "interegular.utils.simple_parser.SimpleParser.anyof",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_انيوف_ب": "interegular.utils.simple_parser.SimpleParser.anyof_b",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_بارس": "interegular.utils.simple_parser.SimpleParser.parse",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_بدء": "interegular.utils.simple_parser.SimpleParser.start",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_ستاتيك": "interegular.utils.simple_parser.SimpleParser.static",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_ستاتيك_ب": "interegular.utils.simple_parser.SimpleParser.static_b",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_مولتيبل": "interegular.utils.simple_parser.SimpleParser.multiple",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_نو_طابق": "interegular.utils.simple_parser.NoMatch",
    "ينتيريجولار_وتيلس_سيمبل_بارسير_نوماتش": "interegular.utils.simple_parser.nomatch",
}

INTEREGULAR_CONSTS = {
}

IMPORT_MODULES = ['interegular', 'interegular.comparator', 'interegular.fsm', 'interegular.patterns', 'interegular.utils', 'interegular.utils.simple_parser']
IMPORT_CHECK = r"(?<![\w.])(?:interegular)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTEREGULAR_HELP = [
    "# interegular - مكتبة interegular للغة APL",
]

_INTEREGULAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _interegular_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTEREGULAR_CONSTS:
        return INTEREGULAR_CONSTS[word]
    if word in INTEREGULAR_FUNCS:
        return INTEREGULAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTEREGULAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTEREGULAR_TOKEN.sub(_interegular_replace, text)
