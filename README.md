Last updated: 2026-12-04

# مكتبة interegular للغة APL

مكتبة interegular للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `interegular`.

## التثبيت

```
عمار مكتبة تحميل interegular
```

أو من داخل مشروعك:

```apl
استورد interegular
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `interegular`، فلازم تكون متسطبة:

```
pip install interegular
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 72، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتيريجولار_باتيرنس_RE_أعلام` | `interegular.patterns.REFlags` | دالة |
| `ينتيريجولار_باتيرنس_باتيرن` | `interegular.patterns.Pattern` | دالة |
| `ينتيريجولار_باتيرنس_باتيرن_إلى_فسم` | `interegular.patterns.Pattern.to_fsm` | دالة |
| `ينتيريجولار_باتيرنس_باتيرن_سيمبليفي` | `interegular.patterns.Pattern.simplify` | دالة |
| `ينتيريجولار_باتيرنس_باتيرن_ويث_أعلام` | `interegular.patterns.Pattern.with_flags` | دالة |
| `ينتيريجولار_باتيرنس_بارس_باتيرن` | `interegular.patterns.parse_pattern` | دالة |
| `ينتيريجولار_باتيرنس_ونسوبورتيد` | `interegular.patterns.Unsupported` | دالة |
| `ينتيريجولار_باتيرنس_ينفاليد_سينتاكس` | `interegular.patterns.InvalidSyntax` | دالة |
| `ينتيريجولار_فسم_FSM` | `interegular.fsm.FSM` | دالة |
| `ينتيريجولار_فسم_FSM_اتحاد` | `interegular.fsm.FSM.union` | دالة |
| `ينتيريجولار_فسم_FSM_اكسيبتس` | `interegular.fsm.FSM.accepts` | دالة |
| `ينتيريجولار_فسم_FSM_انسخ` | `interegular.fsm.FSM.copy` | دالة |
| `ينتيريجولار_فسم_FSM_تقاطع` | `interegular.fsm.FSM.intersection` | دالة |
| `ينتيريجولار_فسم_FSM_تيميس` | `interegular.fsm.FSM.times` | دالة |
| `ينتيريجولار_فسم_FSM_جزئية` | `interegular.fsm.FSM.issubset` | دالة |
| `ينتيريجولار_فسم_FSM_ديريف` | `interegular.fsm.FSM.derive` | دالة |
| `ينتيريجولار_فسم_FSM_ديفيرينت` | `interegular.fsm.FSM.different` | دالة |
| `ينتيريجولار_فسم_FSM_ريدوك` | `interegular.fsm.FSM.reduce` | دالة |
| `ينتيريجولار_فسم_FSM_ستار` | `interegular.fsm.FSM.star` | دالة |
| `ينتيريجولار_فسم_FSM_سترينجس` | `interegular.fsm.FSM.strings` | دالة |
| `ينتيريجولار_فسم_FSM_شاملة` | `interegular.fsm.FSM.issuperset` | دالة |
| `ينتيريجولار_فسم_FSM_فرق` | `interegular.fsm.FSM.difference` | دالة |
| `ينتيريجولار_فسم_FSM_كارديناليتي` | `interegular.fsm.FSM.cardinality` | دالة |
| `ينتيريجولار_فسم_FSM_كونكاتينات` | `interegular.fsm.FSM.concatenate` | دالة |
| `ينتيريجولار_فسم_FSM_متماثل_فرق` | `interegular.fsm.FSM.symmetric_difference` | دالة |
| `ينتيريجولار_فسم_FSM_معكوس` | `interegular.fsm.FSM.reversed` | دالة |
| `ينتيريجولار_فسم_FSM_يسبروبيرسوبسيت` | `interegular.fsm.FSM.ispropersubset` | دالة |
| `ينتيريجولار_فسم_FSM_يسبروبيرسوبيرسيت` | `interegular.fsm.FSM.ispropersuperset` | دالة |
| `ينتيريجولار_فسم_FSM_يسديسجوينت` | `interegular.fsm.FSM.isdisjoint` | دالة |
| `ينتيريجولار_فسم_FSM_يسليف` | `interegular.fsm.FSM.islive` | دالة |
| `ينتيريجولار_فسم_FSM_يفيريثينجبوت` | `interegular.fsm.FSM.everythingbut` | دالة |
| `ينتيريجولار_فسم_FSM_يكويفالينت` | `interegular.fsm.FSM.equivalent` | دالة |
| `ينتيريجولار_فسم_FSM_يمبتي` | `interegular.fsm.FSM.empty` | دالة |
| `ينتيريجولار_فسم_الفابيت` | `interegular.fsm.Alphabet` | دالة |
| `ينتيريجولار_فسم_الفابيت_اتحاد` | `interegular.fsm.Alphabet.union` | دالة |
| `ينتيريجولار_فسم_الفابيت_انسخ` | `interegular.fsm.Alphabet.copy` | دالة |
| `ينتيريجولار_فسم_الفابيت_فروم_جراوبس` | `interegular.fsm.Alphabet.from_groups` | دالة |
| `ينتيريجولار_فسم_الفابيت_ينتيرسيكت` | `interegular.fsm.Alphabet.intersect` | دالة |
| `ينتيريجولار_فسم_باراليل` | `interegular.fsm.parallel` | دالة |
| `ينتيريجولار_فسم_كراول` | `interegular.fsm.crawl` | دالة |
| `ينتيريجولار_فسم_كراول_هاش_نو_نتيجة` | `interegular.fsm.crawl_hash_no_result` | دالة |
| `ينتيريجولار_فسم_نول` | `interegular.fsm.null` | دالة |
| `ينتيريجولار_فسم_نيك_حرف_جمّع` | `interegular.fsm.nice_char_group` | دالة |
| `ينتيريجولار_فسم_وبليفيون_خطأ` | `interegular.fsm.OblivionError` | دالة |
| `ينتيريجولار_فسم_يبسيلون` | `interegular.fsm.epsilon` | دالة |
| `ينتيريجولار_كومبار_باتيرنس` | `interegular.compare_patterns` | دالة |
| `ينتيريجولار_كومبار_ريجيكسيس` | `interegular.compare_regexes` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور` | `interegular.comparator.Comparator` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_تشيك` | `interegular.comparator.Comparator.check` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_جلب_فسم` | `interegular.comparator.Comparator.get_fsm` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_جلب_يكسامبل_وفيرلاب` | `interegular.comparator.Comparator.get_example_overlap` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_عدد_ماركيد_أزواج` | `interegular.comparator.Comparator.count_marked_pairs` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_فروم_ريجيكسيس` | `interegular.comparator.Comparator.from_regexes` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_مارك` | `interegular.comparator.Comparator.mark` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_هل_ماركيد` | `interegular.comparator.Comparator.is_marked` | دالة |
| `ينتيريجولار_كومباراتور_كومباراتور_يسديسجوينت` | `interegular.comparator.Comparator.isdisjoint` | دالة |
| `ينتيريجولار_كومباراتور_يكسامبل_كوليسيون` | `interegular.comparator.ExampleCollision` | دالة |
| `ينتيريجولار_كومباراتور_يكسامبل_كوليسيون_فورمات_مولتيلين` | `interegular.comparator.ExampleCollision.format_multiline` | دالة |
| `ينتيريجولار_وتيلس_سوفت_ريبر` | `interegular.utils.soft_repr` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير` | `interegular.utils.simple_parser.SimpleParser` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_أي` | `interegular.utils.simple_parser.SimpleParser.any` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_أي_بوت` | `interegular.utils.simple_parser.SimpleParser.any_but` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_اطّلع_ستاتيك` | `interegular.utils.simple_parser.SimpleParser.peek_static` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_انيوف` | `interegular.utils.simple_parser.SimpleParser.anyof` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_انيوف_ب` | `interegular.utils.simple_parser.SimpleParser.anyof_b` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_بارس` | `interegular.utils.simple_parser.SimpleParser.parse` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_بدء` | `interegular.utils.simple_parser.SimpleParser.start` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_ستاتيك` | `interegular.utils.simple_parser.SimpleParser.static` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_ستاتيك_ب` | `interegular.utils.simple_parser.SimpleParser.static_b` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_سيمبل_بارسير_مولتيبل` | `interegular.utils.simple_parser.SimpleParser.multiple` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_نو_طابق` | `interegular.utils.simple_parser.NoMatch` | دالة |
| `ينتيريجولار_وتيلس_سيمبل_بارسير_نوماتش` | `interegular.utils.simple_parser.nomatch` | دالة |
