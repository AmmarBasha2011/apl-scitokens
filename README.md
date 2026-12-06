# مكتبة scitokens للغة APL

مكتبة scitokens للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scitokens`.

## التثبيت

```
عمار مكتبة تحميل scitokens
```

أو من داخل مشروعك:

```apl
استورد scitokens
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scitokens`، فلازم تكون متسطبة:

```
pip install scitokens
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 64، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتوكينس_تولس_ادمين_أضف_مفتاح_أضف_ارجس` | `scitokens.tools.admin_add_key.add_args` | دالة |
| `سيتوكينس_تولس_ادمين_أضف_مفتاح_مين` | `scitokens.tools.admin_add_key.main` | دالة |
| `سيتوكينس_تولس_ادمين_إنشاء_توكين_أضف_ارجس` | `scitokens.tools.admin_create_token.add_args` | دالة |
| `سيتوكينس_تولس_ادمين_إنشاء_توكين_مين` | `scitokens.tools.admin_create_token.main` | دالة |
| `سيتوكينس_تولس_ادمين_إنشاء_مفتاح_أضف_ارجس` | `scitokens.tools.admin_create_key.add_args` | دالة |
| `سيتوكينس_تولس_ادمين_إنشاء_مفتاح_مين` | `scitokens.tools.admin_create_key.main` | دالة |
| `سيتوكينس_تولس_ادمين_احذف_مفتاح_أضف_ارجس` | `scitokens.tools.admin_remove_key.add_args` | دالة |
| `سيتوكينس_تولس_ادمين_احذف_مفتاح_مين` | `scitokens.tools.admin_remove_key.main` | دالة |
| `سيتوكينس_تولس_ادمين_حدّث_مفاتيح_أضف_ارجس` | `scitokens.tools.admin_update_keys.add_args` | دالة |
| `سيتوكينس_تولس_ادمين_حدّث_مفاتيح_مين` | `scitokens.tools.admin_update_keys.main` | دالة |
| `سيتوكينس_تولس_ادمين_قائمة_مفاتيح_مين` | `scitokens.tools.admin_list_keys.main` | دالة |
| `سيتوكينس_تولس_فيريفي_توكين_أضف_ارجس` | `scitokens.tools.verify_token.add_args` | دالة |
| `سيتوكينس_تولس_فيريفي_توكين_مين` | `scitokens.tools.verify_token.main` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين` | `scitokens.scitokens.SciToken` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_جلب` | `scitokens.scitokens.SciToken.get` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_حدّث_كليمس` | `scitokens.scitokens.SciToken.update_claims` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_ديسكوفير` | `scitokens.scitokens.SciToken.discover` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_ديسيرياليز` | `scitokens.scitokens.SciToken.deserialize` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_سيرياليز` | `scitokens.scitokens.SciToken.serialize` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_فيريفي` | `scitokens.scitokens.SciToken.verify` | دالة |
| `سيتوكينس_سيتوكينس_سي_توكين_كليمس` | `scitokens.scitokens.SciToken.claims` | دالة |
| `سيتوكينس_سيتوكينس_فاليداتور` | `scitokens.scitokens.Validator` | دالة |
| `سيتوكينس_سيتوكينس_فاليداتور_أضف_فاليداتور` | `scitokens.scitokens.Validator.add_validator` | دالة |
| `سيتوكينس_سيتوكينس_فاليداتور_فاليدات` | `scitokens.scitokens.Validator.validate` | دالة |
| `سيتوكينس_سيتوكينس_فاليداتيون_فيلور` | `scitokens.scitokens.ValidationFailure` | دالة |
| `سيتوكينس_سيتوكينس_كليم_ينفاليد` | `scitokens.scitokens.ClaimInvalid` | دالة |
| `سيتوكينس_سيتوكينس_ميسينج_كليمس` | `scitokens.scitokens.MissingClaims` | دالة |
| `سيتوكينس_سيتوكينس_نو_ريجيستيريد_فاليداتور` | `scitokens.scitokens.NoRegisteredValidator` | دالة |
| `سيتوكينس_سيتوكينس_ينفاليد_اوثوريزاتيون_ريساورك` | `scitokens.scitokens.InvalidAuthorizationResource` | دالة |
| `سيتوكينس_سيتوكينس_ينفاليد_مسار_خطأ` | `scitokens.scitokens.InvalidPathError` | دالة |
| `سيتوكينس_سيتوكينس_ينفورسير` | `scitokens.scitokens.Enforcer` | دالة |
| `سيتوكينس_سيتوكينس_ينفورسير_أضف_فاليداتور` | `scitokens.scitokens.Enforcer.add_validator` | دالة |
| `سيتوكينس_سيتوكينس_ينفورسير_تيست` | `scitokens.scitokens.Enforcer.test` | دالة |
| `سيتوكينس_سيتوكينس_ينفورسير_جينيرات_اكلس` | `scitokens.scitokens.Enforcer.generate_acls` | دالة |
| `سيتوكينس_سيتوكينس_ينفورسيمينت_خطأ` | `scitokens.scitokens.EnforcementError` | دالة |
| `سيتوكينس_وتيلس_إعداد_جلب` | `scitokens.utils.config.get` | دالة |
| `سيتوكينس_وتيلس_إعداد_جلب_صحيح` | `scitokens.utils.config.get_int` | دالة |
| `سيتوكينس_وتيلس_إعداد_ضبط_إعداد` | `scitokens.utils.config.set_config` | دالة |
| `سيتوكينس_وتيلس_بايتات_فروم_لونج` | `scitokens.utils.bytes_from_long` | دالة |
| `سيتوكينس_وتيلس_ديكود_أساس_64` | `scitokens.utils.decode_base64` | دالة |
| `سيتوكينس_وتيلس_ديمو_بارسيد_توكين` | `scitokens.utils.demo.parsed_token` | دالة |
| `سيتوكينس_وتيلس_ديمو_توكين` | `scitokens.utils.demo.token` | دالة |
| `سيتوكينس_وتيلس_سيتوكينس_بروتيكت_بروتيكت` | `scitokens.utils.scitokens_protect.protect` | دالة |
| `سيتوكينس_وتيلس_سيتوكينس_بروتيكت_ستوف` | `scitokens.utils.scitokens_protect.stuff` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة` | `scitokens.utils.keycache.KeyCache` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_أضف_مفتاح` | `scitokens.utils.keycache.KeyCache.add_key` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_احذف_مفتاح` | `scitokens.utils.keycache.KeyCache.remove_key` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_ادكينفو` | `scitokens.utils.keycache.KeyCache.addkeyinfo` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_جيتكينفو` | `scitokens.utils.keycache.KeyCache.getkeyinfo` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_جيتينستانك` | `scitokens.utils.keycache.KeyCache.getinstance` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_حدّث_كل_مفاتيح` | `scitokens.utils.keycache.KeyCache.update_all_keys` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_مفتاح_ذاكرة_مؤقتة_قائمة_مفاتيح` | `scitokens.utils.keycache.KeyCache.list_keys` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_ونابل_إلى_اكتب_مفتاح_ذاكرة_مؤقتة` | `scitokens.utils.keycache.UnableToWriteKeyCache` | دالة |
| `سيتوكينس_وتيلس_لونج_فروم_بايتات` | `scitokens.utils.long_from_bytes` | دالة |
| `سيتوكينس_وتيلس_نص_فروم_لونج` | `scitokens.utils.string_from_long` | دالة |
| `سيتوكينس_وتيلس_يرورس_سي_توكينس_استثناء` | `scitokens.utils.errors.SciTokensException` | دالة |
| `سيتوكينس_وتيلس_يرورس_ميسينج_مفتاح_استثناء` | `scitokens.utils.errors.MissingKeyException` | دالة |
| `سيتوكينس_وتيلس_يرورس_ميسينج_يسوير_استثناء` | `scitokens.utils.errors.MissingIssuerException` | دالة |
| `سيتوكينس_وتيلس_يرورس_نون_HTTPS_يسوير` | `scitokens.utils.errors.NonHTTPSIssuer` | دالة |
| `سيتوكينس_وتيلس_يرورس_ونابل_إلى_إنشاء_ذاكرة_مؤقتة` | `scitokens.utils.errors.UnableToCreateCache` | دالة |
| `سيتوكينس_وتيلس_يرورس_ونسوبورتيد_مفتاح_استثناء` | `scitokens.utils.errors.UnsupportedKeyException` | دالة |
| `سيتوكينس_وتيلس_يرورس_ينفاليد_توكين_فورمات` | `scitokens.utils.errors.InvalidTokenFormat` | دالة |
| `سيتوكينس_ورلتولس_نورماليز_مسار` | `scitokens.urltools.normalize_path` | دالة |
| `سيتوكينس_ورلتولس_ونكوت` | `scitokens.urltools.unquote` | دالة |
| `سيتوكينس_وتيلس_كيكاتش_CACHE_فيلينام` | `scitokens.utils.keycache.CACHE_FILENAME` | ثابت |
