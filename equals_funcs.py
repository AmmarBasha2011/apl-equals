"""مولّد تلقائياً — مكتبة equals لـ APL.

مكتبة equals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية equals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EQUALS_FUNCS = {
    "يكوالس_كونسترينتس_أرقام_بيتوين_بيتوين": "equals.constraints.numbers.between.Between",
    "يكوالس_كونسترينتس_أرقام_جريتير_ثان_جريتير_ثان": "equals.constraints.numbers.greater_than.GreaterThan",
    "يكوالس_كونسترينتس_أرقام_جريتير_ثان_ور_يكوال_جريتير_ثان_ور_يكوال": "equals.constraints.numbers.greater_than_or_equal.GreaterThanOrEqual",
    "يكوالس_كونسترينتس_أرقام_ليس_ثان_ليس_ثان": "equals.constraints.numbers.less_than.LessThan",
    "يكوالس_كونسترينتس_أرقام_ليس_ثان_ور_يكوال_ليس_ثان_ور_يكوال": "equals.constraints.numbers.less_than_or_equal.LessThanOrEqual",
    "يكوالس_كونسترينتس_أساس_أساس": "equals.constraints.base.Base",
    "يكوالس_كونسترينتس_انيثينج_خطأ_انيثينج_خطأ": "equals.constraints.anything_false.AnythingFalse",
    "يكوالس_كونسترينتس_انيثينج_صحيح_انيثينج_صحيح": "equals.constraints.anything_true.AnythingTrue",
    "يكوالس_كونسترينتس_سترينجس_ريجيكس_ريجيكس": "equals.constraints.strings.regex.Regex",
    "يكوالس_كونسترينتس_سترينجس_ستارتسويث_ستارتس_ويث": "equals.constraints.strings.startswith.StartsWith",
    "يكوالس_كونسترينتس_سترينجس_يندسويث_نهاية_ويث": "equals.constraints.strings.endswith.EndsWith",
    "يكوالس_كونسترينتس_طول_طول": "equals.constraints.length.Length",
    "يكوالس_كونسترينتس_كونتينينج_فقط_كونتينينج_فقط": "equals.constraints.containing_only.ContainingOnly",
    "يكوالس_كونسترينتس_كونتينينج_كونتينينج": "equals.constraints.containing.Containing",
    "يكوالس_كونسترينتس_كونسترينت": "equals.constraints.constraint",
    "يكوالس_كونسترينتس_كونسترينتس": "equals.constraints.Constraints",
    "يكوالس_كونسترينتس_كونسترينتس_بيتوين": "equals.constraints.Constraints.between",
    "يكوالس_كونسترينتس_كونسترينتس_جريتير_ثان": "equals.constraints.Constraints.greater_than",
    "يكوالس_كونسترينتس_كونسترينتس_جريتير_ثان_ور_يكوال_إلى": "equals.constraints.Constraints.greater_than_or_equal_to",
    "يكوالس_كونسترينتس_كونسترينتس_ستارتينج_ويث": "equals.constraints.Constraints.starting_with",
    "يكوالس_كونسترينتس_كونسترينتس_كونتينينج": "equals.constraints.Constraints.containing",
    "يكوالس_كونسترينتس_كونسترينتس_كونتينينج_فقط": "equals.constraints.Constraints.containing_only",
    "يكوالس_كونسترينتس_كونسترينتس_ليس_ثان": "equals.constraints.Constraints.less_than",
    "يكوالس_كونسترينتس_كونسترينتس_ليس_ثان_ور_يكوال_إلى": "equals.constraints.Constraints.less_than_or_equal_to",
    "يكوالس_كونسترينتس_كونسترينتس_ماتشينج": "equals.constraints.Constraints.matching",
    "يكوالس_كونسترينتس_كونسترينتس_نوت_كونتينينج": "equals.constraints.Constraints.not_containing",
    "يكوالس_كونسترينتس_كونسترينتس_ويث_اترس": "equals.constraints.Constraints.with_attrs",
    "يكوالس_كونسترينتس_كونسترينتس_ويث_طول": "equals.constraints.Constraints.with_length",
    "يكوالس_كونسترينتس_كونسترينتس_يندينج_ويث": "equals.constraints.Constraints.ending_with",
    "يكوالس_كونسترينتس_نوت_كونتينينج_نوت_كونتينينج": "equals.constraints.not_containing.NotContaining",
    "يكوالس_كونسترينتس_ويث_اترس_ويث_اترس": "equals.constraints.with_attrs.WithAttrs",
    "يكوالس_يكوالس_يكوالس": "equals.equals.Equals",
}

EQUALS_CONSTS = {
}

IMPORT_MODULES = ['equals', 'equals.constraints', 'equals.constraints.anything_false', 'equals.constraints.anything_true', 'equals.constraints.base', 'equals.constraints.containing', 'equals.constraints.containing_only', 'equals.constraints.length', 'equals.constraints.not_containing', 'equals.constraints.numbers.between', 'equals.constraints.numbers.greater_than', 'equals.constraints.numbers.greater_than_or_equal', 'equals.constraints.numbers.less_than', 'equals.constraints.numbers.less_than_or_equal', 'equals.constraints.strings.endswith', 'equals.constraints.strings.regex', 'equals.constraints.strings.startswith', 'equals.constraints.with_attrs', 'equals.equals']
IMPORT_CHECK = r"(?<![\w.])(?:equals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EQUALS_HELP = [
    "# equals - مكتبة equals للغة APL",
]

_EQUALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _equals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EQUALS_CONSTS:
        return EQUALS_CONSTS[word]
    if word in EQUALS_FUNCS:
        return EQUALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EQUALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EQUALS_TOKEN.sub(_equals_replace, text)
