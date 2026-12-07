"""مولّد تلقائياً — مكتبة citeurl لـ APL.

مكتبة citeurl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية citeurl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CITEURL_FUNCS = {
    "سيتيورل_اوثوريتي_اوثوريتي": "citeurl.authority.Authority",
    "سيتيورل_اوثوريتي_اوثوريتي_URL": "citeurl.authority.Authority.URL",
    "سيتيورل_اوثوريتي_اوثوريتي_اسم": "citeurl.authority.Authority.name",
    "سيتيورل_اوثوريتي_قائمة_اوثوريتيس": "citeurl.authority.list_authorities",
    "سيتيورل_توكينس_توكين_نوع": "citeurl.tokens.TokenType",
    "سيتيورل_توكينس_توكين_نوع_إلى_قاموس": "citeurl.tokens.TokenType.to_dict",
    "سيتيورل_توكينس_توكين_نوع_فروم_قاموس": "citeurl.tokens.TokenType.from_dict",
    "سيتيورل_توكينس_توكين_نوع_نورماليز": "citeurl.tokens.TokenType.normalize",
    "سيتيورل_توكينس_توكين_وبيراتيون": "citeurl.tokens.TokenOperation",
    "سيتيورل_توكينس_توكين_وبيراتيون_إلى_قاموس": "citeurl.tokens.TokenOperation.to_dict",
    "سيتيورل_توكينس_توكين_وبيراتيون_فروم_قاموس": "citeurl.tokens.TokenOperation.from_dict",
    "سيتيورل_توكينس_توكين_وبيراتيون_موديفي_قاموس": "citeurl.tokens.TokenOperation.modify_dict",
    "سيتيورل_توكينس_نص_بويلدير": "citeurl.tokens.StringBuilder",
    "سيتيورل_توكينس_نص_بويلدير_إلى_قاموس": "citeurl.tokens.StringBuilder.to_dict",
    "سيتيورل_توكينس_نص_بويلدير_فروم_قاموس": "citeurl.tokens.StringBuilder.from_dict",
    "سيتيورل_ريجيكس_مودس_بروسيس_باتيرن": "citeurl.regex_mods.process_pattern",
    "سيتيورل_ريجيكس_مودس_طابق_ريجيكسيس": "citeurl.regex_mods.match_regexes",
    "سيتيورل_سيتاتور_أدرج_لينكس": "citeurl.citator.insert_links",
    "سيتيورل_سيتاتور_تيمبلات": "citeurl.citator.Template",
    "سيتيورل_سيتاتور_تيمبلات_إلى_قاموس": "citeurl.citator.Template.to_dict",
    "سيتيورل_سيتاتور_تيمبلات_إلى_يامل": "citeurl.citator.Template.to_yaml",
    "سيتيورل_سيتاتور_تيمبلات_سيت": "citeurl.citator.Template.cite",
    "سيتيورل_سيتاتور_تيمبلات_فروم_قاموس": "citeurl.citator.Template.from_dict",
    "سيتيورل_سيتاتور_تيمبلات_قائمة_لونجفورم_سيتيس": "citeurl.citator.Template.list_longform_cites",
    "سيتيورل_سيتاتور_سيت": "citeurl.citator.cite",
    "سيتيورل_سيتاتور_سيتاتور": "citeurl.citator.Citator",
    "سيتيورل_سيتاتور_سيتاتور_أدرج_لينكس": "citeurl.citator.Citator.insert_links",
    "سيتيورل_سيتاتور_سيتاتور_إلى_يامل": "citeurl.citator.Citator.to_yaml",
    "سيتيورل_سيتاتور_سيتاتور_حمّل_يامل": "citeurl.citator.Citator.load_yaml",
    "سيتيورل_سيتاتور_سيتاتور_سيت": "citeurl.citator.Citator.cite",
    "سيتيورل_سيتاتور_سيتاتور_فروم_يامل": "citeurl.citator.Citator.from_yaml",
    "سيتيورل_سيتاتور_سيتاتور_قائمة_اوثوريتيس": "citeurl.citator.Citator.list_authorities",
    "سيتيورل_سيتاتور_سيتاتور_قائمة_سيتيس": "citeurl.citator.Citator.list_cites",
    "سيتيورل_سيتاتور_قائمة_سيتيس": "citeurl.citator.list_cites",
    "سيتيورل_سيتاتيون_سيتاتيون": "citeurl.citation.Citation",
    "سيتيورل_سيتاتيون_سيتاتيون_جلب_التالي_تشيلد": "citeurl.citation.Citation.get_next_child",
    "سيتيورل_سيتاتيون_سيتاتيون_جلب_شورتفورم_سيتيس": "citeurl.citation.Citation.get_shortform_cites",
    "سيتيورل_سيتاتيون_سيتاتيون_جلب_يدفورم_سيت": "citeurl.citation.Citation.get_idform_cite",
    "سيتيورل_كلي_مين": "citeurl.cli.main",
    "سيتيورل_مدكس_سيت_URL_يكستينسيون": "citeurl.mdx.CiteURLExtension",
    "سيتيورل_مدكس_سيت_URL_يكستينسيون_مدّد_ماركدون": "citeurl.mdx.CiteURLExtension.extendMarkdown",
    "سيتيورل_مدكس_سيتاتيون_بوستبروسيسور": "citeurl.mdx.CitationPostprocessor",
    "سيتيورل_مدكس_سيتاتيون_بوستبروسيسور_شغّل": "citeurl.mdx.CitationPostprocessor.run",
    "سيتيورل_مدكس_ماك_يكستينسيون": "citeurl.mdx.makeExtension",
    "سيتيورل_ويب_ريساورسيس_ساورسيس_تابل": "citeurl.web.resources.sources_table",
    "سيتيورل_ويب_ريساورسيس_فورمات_باج": "citeurl.web.resources.format_page",
    "سيتيورل_ويب_ريساورسيس_ونيفي_ريجيكس": "citeurl.web.resources.unify_regex",
    "سيتيورل_ويب_سيرفير_اب": "citeurl.web.server.App",
    "سيتيورل_ويب_سيرفير_سيرف": "citeurl.web.server.serve",
    "سيتيورل_ويب_ماكيجس_ماكيجس": "citeurl.web.makejs.makejs",
}

CITEURL_CONSTS = {
    "سيتيورل_كلي_سوبريس": "citeurl.cli.SUPPRESS",
    "سيتيورل_ويب_ريساورسيس_PAGE_تيمبلات": "citeurl.web.resources.PAGE_TEMPLATE",
    "سيتيورل_ويب_ريساورسيس_ساورسيس_TABLE": "citeurl.web.resources.SOURCES_TABLE",
    "سيتيورل_ويب_ريساورسيس_ساورسيس_TABLE_ROW": "citeurl.web.resources.SOURCES_TABLE_ROW",
    "سيتيورل_ويب_ريساورسيس_فيرسيون": "citeurl.web.resources.VERSION",
    "سيتيورل_ويب_سيرفير_ERROR_400": "citeurl.web.server.ERROR_400",
    "سيتيورل_ويب_سيرفير_ERROR_413": "citeurl.web.server.ERROR_413",
    "سيتيورل_ويب_سيرفير_ERROR_501": "citeurl.web.server.ERROR_501",
    "سيتيورل_ويب_سيرفير_INDEX_PAGE": "citeurl.web.server.INDEX_PAGE",
    "سيتيورل_ويب_سيرفير_INFO_PAGE": "citeurl.web.server.INFO_PAGE",
    "سيتيورل_ويب_سيرفير_بارسير_PAGE": "citeurl.web.server.PARSER_PAGE",
    "سيتيورل_ويب_سيرفير_سيتاتيونس_PAGE": "citeurl.web.server.CITATIONS_PAGE",
    "سيتيورل_ويب_ماكيجس_PAGE": "citeurl.web.makejs.PAGE",
    "سيتيورل_ويب_ماكيجس_فيرسيون": "citeurl.web.makejs.VERSION",
    "سيتيورل_ويب_ماكيجس_كوبيريغت_ميساج": "citeurl.web.makejs.COPYRIGHT_MESSAGE",
}

IMPORT_MODULES = ['citeurl', 'citeurl.authority', 'citeurl.citation', 'citeurl.citator', 'citeurl.cli', 'citeurl.mdx', 'citeurl.regex_mods', 'citeurl.tokens', 'citeurl.web.makejs', 'citeurl.web.resources', 'citeurl.web.server']
IMPORT_CHECK = r"(?<![\w.])(?:citeurl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CITEURL_HELP = [
    "# citeurl - مكتبة citeurl للغة APL",
]

_CITEURL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _citeurl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CITEURL_CONSTS:
        return CITEURL_CONSTS[word]
    if word in CITEURL_FUNCS:
        return CITEURL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CITEURL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CITEURL_TOKEN.sub(_citeurl_replace, text)
