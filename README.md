Last updated: 2026-12-07

# مكتبة pymaven_patch للغة APL

مكتبة pymaven للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymaven`.

## التثبيت

```
عمار مكتبة تحميل pymaven_patch
```

أو من داخل مشروعك:

```apl
استورد pymaven
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymaven`، فلازم تكون متسطبة:

```
pip install pymaven-patch
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 51، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمافين_ارتيفاكت_ارتيفاكت` | `pymaven.artifact.Artifact` | دالة |
| `بيمافين_بوم_بوم` | `pymaven.pom.Pom` | دالة |
| `بيمافين_بوم_بوم_بارس` | `pymaven.pom.Pom.parse` | دالة |
| `بيمافين_بوم_بوم_بيك_فيرسيون` | `pymaven.pom.Pom.pick_version` | دالة |
| `بيمافين_بوم_بوم_تكرار_بويلد_ديبيندينسيس` | `pymaven.pom.Pom.iter_build_dependencies` | دالة |
| `بيمافين_بوم_بوم_تكرار_ديبيندينسيس` | `pymaven.pom.Pom.iter_dependencies` | دالة |
| `بيمافين_بوم_بوم_جلب_بويلد_ديبيندينسيس` | `pymaven.pom.Pom.get_build_dependencies` | دالة |
| `بيمافين_بوم_بوم_جلب_ديبيندينسيس` | `pymaven.pom.Pom.get_dependencies` | دالة |
| `بيمافين_بوم_بوم_فرومسترينج` | `pymaven.pom.Pom.fromstring` | دالة |
| `بيمافين_بوم_ستريب_ناميسباك` | `pymaven.pom.strip_namespace` | دالة |
| `بيمافين_فيرسيونينج_ريستريكتيون` | `pymaven.versioning.Restriction` | دالة |
| `بيمافين_فيرسيونينج_ريستريكتيون_فرومسترينج` | `pymaven.versioning.Restriction.fromstring` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون` | `pymaven.versioning.Version` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_فرومسترينج` | `pymaven.versioning.Version.fromstring` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_مدى` | `pymaven.versioning.VersionRange` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_مدى_ريستريكت` | `pymaven.versioning.VersionRange.restrict` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_مدى_طابق_فيرسيون` | `pymaven.versioning.VersionRange.match_version` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_مدى_فروم_فيرسيون` | `pymaven.versioning.VersionRange.from_version` | دالة |
| `بيمافين_فيرسيونينج_فيرسيون_مدى_فرومسترينج` | `pymaven.versioning.VersionRange.fromstring` | دالة |
| `بيمافين_فيرسيونينج_قائمة_2_صف` | `pymaven.versioning.list2tuple` | دالة |
| `بيمافين_كلينت_ذاكرة_مؤقتة` | `pymaven.client.Cache` | دالة |
| `بيمافين_كلينت_ذاكرة_مؤقتة_جلب` | `pymaven.client.Cache.get` | دالة |
| `بيمافين_كلينت_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `pymaven.client.Cache.cache` | دالة |
| `بيمافين_كلينت_ستروكت` | `pymaven.client.Struct` | دالة |
| `بيمافين_كلينت_ستروكت_تكرار_كونتينت` | `pymaven.client.Struct.iter_content` | دالة |
| `بيمافين_كلينت_لوكال_ريبوسيتوري` | `pymaven.client.LocalRepository` | دالة |
| `بيمافين_كلينت_مافين_كلينت` | `pymaven.client.MavenClient` | دالة |
| `بيمافين_كلينت_مافين_كلينت_جد_ارتيفاكتس` | `pymaven.client.MavenClient.find_artifacts` | دالة |
| `بيمافين_كلينت_مافين_كلينت_جلب_ارتيفاكت` | `pymaven.client.MavenClient.get_artifact` | دالة |
| `بيمافين_كلينت_مافين_كلينت_جلب_ميتاداتا` | `pymaven.client.MavenClient.get_metadata` | دالة |
| `بيمافين_كلينت_مجرد_ريبوسيتوري` | `pymaven.client.AbstractRepository` | دالة |
| `بيمافين_كلينت_مجرد_ريبوسيتوري_افتح` | `pymaven.client.AbstractRepository.open` | دالة |
| `بيمافين_كلينت_مجرد_ريبوسيتوري_جلب_فيرسيونس` | `pymaven.client.AbstractRepository.get_versions` | دالة |
| `بيمافين_كلينت_مجرد_ريبوسيتوري_ليستدير` | `pymaven.client.AbstractRepository.listdir` | دالة |
| `بيمافين_كلينت_مجرد_ريبوسيتوري_يكسيستس` | `pymaven.client.AbstractRepository.exists` | دالة |
| `بيمافين_كلينت_هتب_ريبوسيتوري` | `pymaven.client.HttpRepository` | دالة |
| `بيمافين_كونستانتس_جلب_فيرسيون` | `pymaven.constants.get_version` | دالة |
| `بيمافين_وتيلس_بارس_ساورك` | `pymaven.utils.parse_source` | دالة |
| `بيمافين_وتيلس_حشو` | `pymaven.utils.pad` | دالة |
| `بيمافين_وتيلس_كمب` | `pymaven.utils.cmp` | دالة |
| `بيمافين_وتيلس_ميمويز` | `pymaven.utils.memoize` | دالة |
| `بيمافين_وتيلس_ورلجوين` | `pymaven.utils.urljoin` | دالة |
| `بيمافين_يرورس_ارتيفاكت_بارس_خطأ` | `pymaven.errors.ArtifactParseError` | دالة |
| `بيمافين_يرورس_بارس_خطأ` | `pymaven.errors.ParseError` | دالة |
| `بيمافين_يرورس_بيمافين_خطأ` | `pymaven.errors.PymavenError` | دالة |
| `بيمافين_يرورس_ريبوسيتوري_خطأ` | `pymaven.errors.RepositoryError` | دالة |
| `بيمافين_يرورس_ريستريكتيون_بارس_خطأ` | `pymaven.errors.RestrictionParseError` | دالة |
| `بيمافين_يرورس_فيرسيون_مدى_بارس_خطأ` | `pymaven.errors.VersionRangeParseError` | دالة |
| `بيمافين_يرورس_كلينت_خطأ` | `pymaven.errors.ClientError` | دالة |
| `بيمافين_يرورس_ميسينج_ارتيفاكت_خطأ` | `pymaven.errors.MissingArtifactError` | دالة |
| `بيمافين_يرورس_ميسينج_مسار_خطأ` | `pymaven.errors.MissingPathError` | دالة |
| `بيمافين_بوم_EMPTY_POM` | `pymaven.pom.EMPTY_POM` | ثابت |
| `بيمافين_فيرسيونينج_يكسكلوسيف_CLOSE` | `pymaven.versioning.EXCLUSIVE_CLOSE` | ثابت |
| `بيمافين_فيرسيونينج_يكسكلوسيف_OPEN` | `pymaven.versioning.EXCLUSIVE_OPEN` | ثابت |
| `بيمافين_فيرسيونينج_ينكلوسيف_CLOSE` | `pymaven.versioning.INCLUSIVE_CLOSE` | ثابت |
| `بيمافين_فيرسيونينج_ينكلوسيف_OPEN` | `pymaven.versioning.INCLUSIVE_OPEN` | ثابت |
