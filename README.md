Last updated: 2026-12-07

# مكتبة citeurl للغة APL

مكتبة citeurl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `citeurl`.

## التثبيت

```
عمار مكتبة تحميل citeurl
```

أو من داخل مشروعك:

```apl
استورد citeurl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `citeurl`، فلازم تكون متسطبة:

```
pip install citeurl
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 50، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتيورل_اوثوريتي_اوثوريتي` | `citeurl.authority.Authority` | دالة |
| `سيتيورل_اوثوريتي_اوثوريتي_URL` | `citeurl.authority.Authority.URL` | دالة |
| `سيتيورل_اوثوريتي_اوثوريتي_اسم` | `citeurl.authority.Authority.name` | دالة |
| `سيتيورل_اوثوريتي_قائمة_اوثوريتيس` | `citeurl.authority.list_authorities` | دالة |
| `سيتيورل_توكينس_توكين_نوع` | `citeurl.tokens.TokenType` | دالة |
| `سيتيورل_توكينس_توكين_نوع_إلى_قاموس` | `citeurl.tokens.TokenType.to_dict` | دالة |
| `سيتيورل_توكينس_توكين_نوع_فروم_قاموس` | `citeurl.tokens.TokenType.from_dict` | دالة |
| `سيتيورل_توكينس_توكين_نوع_نورماليز` | `citeurl.tokens.TokenType.normalize` | دالة |
| `سيتيورل_توكينس_توكين_وبيراتيون` | `citeurl.tokens.TokenOperation` | دالة |
| `سيتيورل_توكينس_توكين_وبيراتيون_إلى_قاموس` | `citeurl.tokens.TokenOperation.to_dict` | دالة |
| `سيتيورل_توكينس_توكين_وبيراتيون_فروم_قاموس` | `citeurl.tokens.TokenOperation.from_dict` | دالة |
| `سيتيورل_توكينس_توكين_وبيراتيون_موديفي_قاموس` | `citeurl.tokens.TokenOperation.modify_dict` | دالة |
| `سيتيورل_توكينس_نص_بويلدير` | `citeurl.tokens.StringBuilder` | دالة |
| `سيتيورل_توكينس_نص_بويلدير_إلى_قاموس` | `citeurl.tokens.StringBuilder.to_dict` | دالة |
| `سيتيورل_توكينس_نص_بويلدير_فروم_قاموس` | `citeurl.tokens.StringBuilder.from_dict` | دالة |
| `سيتيورل_ريجيكس_مودس_بروسيس_باتيرن` | `citeurl.regex_mods.process_pattern` | دالة |
| `سيتيورل_ريجيكس_مودس_طابق_ريجيكسيس` | `citeurl.regex_mods.match_regexes` | دالة |
| `سيتيورل_سيتاتور_أدرج_لينكس` | `citeurl.citator.insert_links` | دالة |
| `سيتيورل_سيتاتور_تيمبلات` | `citeurl.citator.Template` | دالة |
| `سيتيورل_سيتاتور_تيمبلات_إلى_قاموس` | `citeurl.citator.Template.to_dict` | دالة |
| `سيتيورل_سيتاتور_تيمبلات_إلى_يامل` | `citeurl.citator.Template.to_yaml` | دالة |
| `سيتيورل_سيتاتور_تيمبلات_سيت` | `citeurl.citator.Template.cite` | دالة |
| `سيتيورل_سيتاتور_تيمبلات_فروم_قاموس` | `citeurl.citator.Template.from_dict` | دالة |
| `سيتيورل_سيتاتور_تيمبلات_قائمة_لونجفورم_سيتيس` | `citeurl.citator.Template.list_longform_cites` | دالة |
| `سيتيورل_سيتاتور_سيت` | `citeurl.citator.cite` | دالة |
| `سيتيورل_سيتاتور_سيتاتور` | `citeurl.citator.Citator` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_أدرج_لينكس` | `citeurl.citator.Citator.insert_links` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_إلى_يامل` | `citeurl.citator.Citator.to_yaml` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_حمّل_يامل` | `citeurl.citator.Citator.load_yaml` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_سيت` | `citeurl.citator.Citator.cite` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_فروم_يامل` | `citeurl.citator.Citator.from_yaml` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_قائمة_اوثوريتيس` | `citeurl.citator.Citator.list_authorities` | دالة |
| `سيتيورل_سيتاتور_سيتاتور_قائمة_سيتيس` | `citeurl.citator.Citator.list_cites` | دالة |
| `سيتيورل_سيتاتور_قائمة_سيتيس` | `citeurl.citator.list_cites` | دالة |
| `سيتيورل_سيتاتيون_سيتاتيون` | `citeurl.citation.Citation` | دالة |
| `سيتيورل_سيتاتيون_سيتاتيون_جلب_التالي_تشيلد` | `citeurl.citation.Citation.get_next_child` | دالة |
| `سيتيورل_سيتاتيون_سيتاتيون_جلب_شورتفورم_سيتيس` | `citeurl.citation.Citation.get_shortform_cites` | دالة |
| `سيتيورل_سيتاتيون_سيتاتيون_جلب_يدفورم_سيت` | `citeurl.citation.Citation.get_idform_cite` | دالة |
| `سيتيورل_كلي_مين` | `citeurl.cli.main` | دالة |
| `سيتيورل_مدكس_سيت_URL_يكستينسيون` | `citeurl.mdx.CiteURLExtension` | دالة |
| `سيتيورل_مدكس_سيت_URL_يكستينسيون_مدّد_ماركدون` | `citeurl.mdx.CiteURLExtension.extendMarkdown` | دالة |
| `سيتيورل_مدكس_سيتاتيون_بوستبروسيسور` | `citeurl.mdx.CitationPostprocessor` | دالة |
| `سيتيورل_مدكس_سيتاتيون_بوستبروسيسور_شغّل` | `citeurl.mdx.CitationPostprocessor.run` | دالة |
| `سيتيورل_مدكس_ماك_يكستينسيون` | `citeurl.mdx.makeExtension` | دالة |
| `سيتيورل_ويب_ريساورسيس_ساورسيس_تابل` | `citeurl.web.resources.sources_table` | دالة |
| `سيتيورل_ويب_ريساورسيس_فورمات_باج` | `citeurl.web.resources.format_page` | دالة |
| `سيتيورل_ويب_ريساورسيس_ونيفي_ريجيكس` | `citeurl.web.resources.unify_regex` | دالة |
| `سيتيورل_ويب_سيرفير_اب` | `citeurl.web.server.App` | دالة |
| `سيتيورل_ويب_سيرفير_سيرف` | `citeurl.web.server.serve` | دالة |
| `سيتيورل_ويب_ماكيجس_ماكيجس` | `citeurl.web.makejs.makejs` | دالة |
| `سيتيورل_كلي_سوبريس` | `citeurl.cli.SUPPRESS` | ثابت |
| `سيتيورل_ويب_ريساورسيس_PAGE_تيمبلات` | `citeurl.web.resources.PAGE_TEMPLATE` | ثابت |
| `سيتيورل_ويب_ريساورسيس_ساورسيس_TABLE` | `citeurl.web.resources.SOURCES_TABLE` | ثابت |
| `سيتيورل_ويب_ريساورسيس_ساورسيس_TABLE_ROW` | `citeurl.web.resources.SOURCES_TABLE_ROW` | ثابت |
| `سيتيورل_ويب_ريساورسيس_فيرسيون` | `citeurl.web.resources.VERSION` | ثابت |
| `سيتيورل_ويب_سيرفير_ERROR_400` | `citeurl.web.server.ERROR_400` | ثابت |
| `سيتيورل_ويب_سيرفير_ERROR_413` | `citeurl.web.server.ERROR_413` | ثابت |
| `سيتيورل_ويب_سيرفير_ERROR_501` | `citeurl.web.server.ERROR_501` | ثابت |
| `سيتيورل_ويب_سيرفير_INDEX_PAGE` | `citeurl.web.server.INDEX_PAGE` | ثابت |
| `سيتيورل_ويب_سيرفير_INFO_PAGE` | `citeurl.web.server.INFO_PAGE` | ثابت |
| `سيتيورل_ويب_سيرفير_بارسير_PAGE` | `citeurl.web.server.PARSER_PAGE` | ثابت |
| `سيتيورل_ويب_سيرفير_سيتاتيونس_PAGE` | `citeurl.web.server.CITATIONS_PAGE` | ثابت |
| `سيتيورل_ويب_ماكيجس_PAGE` | `citeurl.web.makejs.PAGE` | ثابت |
| `سيتيورل_ويب_ماكيجس_فيرسيون` | `citeurl.web.makejs.VERSION` | ثابت |
| `سيتيورل_ويب_ماكيجس_كوبيريغت_ميساج` | `citeurl.web.makejs.COPYRIGHT_MESSAGE` | ثابت |
