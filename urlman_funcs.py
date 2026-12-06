"""مولّد تلقائياً — مكتبة urlman لـ APL.

مكتبة urlman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urlman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URLMAN_FUNCS = {
    "ورلمان_برينت_مي": "urlman.PrintMe",
    "ورلمان_سيرياليزيرس_ورل_مان_فيلد": "urlman.serializers.UrlManField",
    "ورلمان_سيرياليزيرس_ورل_مان_فيلد_إلى_ريبريسينتاتيون": "urlman.serializers.UrlManField.to_representation",
    "ورلمان_ورل_فورماتير": "urlman.UrlFormatter",
    "ورلمان_ورل_فورماتير_جلب_قيمة": "urlman.UrlFormatter.get_value",
    "ورلمان_ورل_فورماتير_فورمات_فيلد": "urlman.UrlFormatter.format_field",
    "ورلمان_ورل_نص": "urlman.UrlString",
    "ورلمان_ورل_نص_فول": "urlman.UrlString.full",
    "ورلمان_ورلس": "urlman.Urls",
    "ورلمان_ورلس_جلب_ستشيم": "urlman.Urls.get_scheme",
    "ورلمان_ورلس_جلب_هوستنام": "urlman.Urls.get_hostname",
    "ورلمان_ورلس_جلب_ورل": "urlman.Urls.get_url",
    "ورلمان_ورلس_جلب_يكسامبل_ورل": "urlman.Urls.get_example_url",
    "ورلمان_ورلس_ميتاكلاس": "urlman.UrlsMetaclass",
}

URLMAN_CONSTS = {
}

IMPORT_MODULES = ['urlman', 'urlman.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:urlman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URLMAN_HELP = [
    "# urlman - مكتبة urlman للغة APL",
]

_URLMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urlman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URLMAN_CONSTS:
        return URLMAN_CONSTS[word]
    if word in URLMAN_FUNCS:
        return URLMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URLMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URLMAN_TOKEN.sub(_urlman_replace, text)
