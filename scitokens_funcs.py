"""مولّد تلقائياً — مكتبة scitokens لـ APL.

مكتبة scitokens للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scitokens، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCITOKENS_FUNCS = {
    "سيتوكينس_تولس_ادمين_أضف_مفتاح_أضف_ارجس": "scitokens.tools.admin_add_key.add_args",
    "سيتوكينس_تولس_ادمين_أضف_مفتاح_مين": "scitokens.tools.admin_add_key.main",
    "سيتوكينس_تولس_ادمين_إنشاء_توكين_أضف_ارجس": "scitokens.tools.admin_create_token.add_args",
    "سيتوكينس_تولس_ادمين_إنشاء_توكين_مين": "scitokens.tools.admin_create_token.main",
    "سيتوكينس_تولس_ادمين_إنشاء_مفتاح_أضف_ارجس": "scitokens.tools.admin_create_key.add_args",
    "سيتوكينس_تولس_ادمين_إنشاء_مفتاح_مين": "scitokens.tools.admin_create_key.main",
    "سيتوكينس_تولس_ادمين_احذف_مفتاح_أضف_ارجس": "scitokens.tools.admin_remove_key.add_args",
    "سيتوكينس_تولس_ادمين_احذف_مفتاح_مين": "scitokens.tools.admin_remove_key.main",
    "سيتوكينس_تولس_ادمين_حدّث_مفاتيح_أضف_ارجس": "scitokens.tools.admin_update_keys.add_args",
    "سيتوكينس_تولس_ادمين_حدّث_مفاتيح_مين": "scitokens.tools.admin_update_keys.main",
    "سيتوكينس_تولس_ادمين_قائمة_مفاتيح_مين": "scitokens.tools.admin_list_keys.main",
    "سيتوكينس_تولس_فيريفي_توكين_أضف_ارجس": "scitokens.tools.verify_token.add_args",
    "سيتوكينس_تولس_فيريفي_توكين_مين": "scitokens.tools.verify_token.main",
    "سيتوكينس_سيتوكينس_سي_توكين": "scitokens.scitokens.SciToken",
    "سيتوكينس_سيتوكينس_سي_توكين_جلب": "scitokens.scitokens.SciToken.get",
    "سيتوكينس_سيتوكينس_سي_توكين_حدّث_كليمس": "scitokens.scitokens.SciToken.update_claims",
    "سيتوكينس_سيتوكينس_سي_توكين_ديسكوفير": "scitokens.scitokens.SciToken.discover",
    "سيتوكينس_سيتوكينس_سي_توكين_ديسيرياليز": "scitokens.scitokens.SciToken.deserialize",
    "سيتوكينس_سيتوكينس_سي_توكين_سيرياليز": "scitokens.scitokens.SciToken.serialize",
    "سيتوكينس_سيتوكينس_سي_توكين_فيريفي": "scitokens.scitokens.SciToken.verify",
    "سيتوكينس_سيتوكينس_سي_توكين_كليمس": "scitokens.scitokens.SciToken.claims",
    "سيتوكينس_سيتوكينس_فاليداتور": "scitokens.scitokens.Validator",
    "سيتوكينس_سيتوكينس_فاليداتور_أضف_فاليداتور": "scitokens.scitokens.Validator.add_validator",
    "سيتوكينس_سيتوكينس_فاليداتور_فاليدات": "scitokens.scitokens.Validator.validate",
    "سيتوكينس_سيتوكينس_فاليداتيون_فيلور": "scitokens.scitokens.ValidationFailure",
    "سيتوكينس_سيتوكينس_كليم_ينفاليد": "scitokens.scitokens.ClaimInvalid",
    "سيتوكينس_سيتوكينس_ميسينج_كليمس": "scitokens.scitokens.MissingClaims",
    "سيتوكينس_سيتوكينس_نو_ريجيستيريد_فاليداتور": "scitokens.scitokens.NoRegisteredValidator",
    "سيتوكينس_سيتوكينس_ينفاليد_اوثوريزاتيون_ريساورك": "scitokens.scitokens.InvalidAuthorizationResource",
    "سيتوكينس_سيتوكينس_ينفاليد_مسار_خطأ": "scitokens.scitokens.InvalidPathError",
    "سيتوكينس_سيتوكينس_ينفورسير": "scitokens.scitokens.Enforcer",
    "سيتوكينس_سيتوكينس_ينفورسير_أضف_فاليداتور": "scitokens.scitokens.Enforcer.add_validator",
    "سيتوكينس_سيتوكينس_ينفورسير_تيست": "scitokens.scitokens.Enforcer.test",
    "سيتوكينس_سيتوكينس_ينفورسير_جينيرات_اكلس": "scitokens.scitokens.Enforcer.generate_acls",
    "سيتوكينس_سيتوكينس_ينفورسيمينت_خطأ": "scitokens.scitokens.EnforcementError",
    "سيتوكينس_وتيلس_إعداد_جلب": "scitokens.utils.config.get",
    "سيتوكينس_وتيلس_إعداد_جلب_صحيح": "scitokens.utils.config.get_int",
    "سيتوكينس_وتيلس_إعداد_ضبط_إعداد": "scitokens.utils.config.set_config",
    "سيتوكينس_وتيلس_بايتات_فروم_لونج": "scitokens.utils.bytes_from_long",
    "سيتوكينس_وتيلس_ديكود_أساس_64": "scitokens.utils.decode_base64",
    "سيتوكينس_وتيلس_ديمو_بارسيد_توكين": "scitokens.utils.demo.parsed_token",
    "سيتوكينس_وتيلس_ديمو_توكين": "scitokens.utils.demo.token",
    "سيتوكينس_وتيلس_سيتوكينس_بروتيكت_بروتيكت": "scitokens.utils.scitokens_protect.protect",
    "سيتوكينس_وتيلس_سيتوكينس_بروتيكت_ستوف": "scitokens.utils.scitokens_protect.stuff",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة": "scitokens.utils.keycache.KeyCache",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_أضف_مفتاح": "scitokens.utils.keycache.KeyCache.add_key",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_احذف_مفتاح": "scitokens.utils.keycache.KeyCache.remove_key",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_ادكينفو": "scitokens.utils.keycache.KeyCache.addkeyinfo",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_جيتكينفو": "scitokens.utils.keycache.KeyCache.getkeyinfo",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_جيتينستانك": "scitokens.utils.keycache.KeyCache.getinstance",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_حدّث_كل_مفاتيح": "scitokens.utils.keycache.KeyCache.update_all_keys",
    "سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_قائمة_مفاتيح": "scitokens.utils.keycache.KeyCache.list_keys",
    "سيتوكينس_وتيلس_كيكاتش_ونابل_إلى_اكتب_مفتاح_ذاكرة_مؤقتة": "scitokens.utils.keycache.UnableToWriteKeyCache",
    "سيتوكينس_وتيلس_لونج_فروم_بايتات": "scitokens.utils.long_from_bytes",
    "سيتوكينس_وتيلس_نص_فروم_لونج": "scitokens.utils.string_from_long",
    "سيتوكينس_وتيلس_يرورس_سي_توكينس_استثناء": "scitokens.utils.errors.SciTokensException",
    "سيتوكينس_وتيلس_يرورس_ميسينج_مفتاح_استثناء": "scitokens.utils.errors.MissingKeyException",
    "سيتوكينس_وتيلس_يرورس_ميسينج_يسوير_استثناء": "scitokens.utils.errors.MissingIssuerException",
    "سيتوكينس_وتيلس_يرورس_نون_HTTPS_يسوير": "scitokens.utils.errors.NonHTTPSIssuer",
    "سيتوكينس_وتيلس_يرورس_ونابل_إلى_إنشاء_ذاكرة_مؤقتة": "scitokens.utils.errors.UnableToCreateCache",
    "سيتوكينس_وتيلس_يرورس_ونسوبورتيد_مفتاح_استثناء": "scitokens.utils.errors.UnsupportedKeyException",
    "سيتوكينس_وتيلس_يرورس_ينفاليد_توكين_فورمات": "scitokens.utils.errors.InvalidTokenFormat",
    "سيتوكينس_ورلتولس_نورماليز_مسار": "scitokens.urltools.normalize_path",
    "سيتوكينس_ورلتولس_ونكوت": "scitokens.urltools.unquote",
}

SCITOKENS_CONSTS = {
    "سيتوكينس_وتيلس_كيكاتش_CACHE_فيلينام": "scitokens.utils.keycache.CACHE_FILENAME",
}

IMPORT_MODULES = ['scitokens', 'scitokens.scitokens', 'scitokens.tools.admin_add_key', 'scitokens.tools.admin_create_key', 'scitokens.tools.admin_create_token', 'scitokens.tools.admin_list_keys', 'scitokens.tools.admin_remove_key', 'scitokens.tools.admin_update_keys', 'scitokens.tools.verify_token', 'scitokens.urltools', 'scitokens.utils', 'scitokens.utils.config', 'scitokens.utils.demo', 'scitokens.utils.errors', 'scitokens.utils.keycache', 'scitokens.utils.scitokens_protect']
IMPORT_CHECK = r"(?<![\w.])(?:scitokens)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCITOKENS_HELP = [
    "# scitokens - مكتبة scitokens للغة APL",
]

_SCITOKENS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scitokens_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCITOKENS_CONSTS:
        return SCITOKENS_CONSTS[word]
    if word in SCITOKENS_FUNCS:
        return SCITOKENS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCITOKENS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCITOKENS_TOKEN.sub(_scitokens_replace, text)
