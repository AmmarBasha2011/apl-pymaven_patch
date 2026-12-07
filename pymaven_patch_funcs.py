"""مولّد تلقائياً — مكتبة pymaven_patch لـ APL.

مكتبة pymaven للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymaven، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMAVEN_PATCH_FUNCS = {
    "بيمافين_ارتيفاكت_ارتيفاكت": "pymaven.artifact.Artifact",
    "بيمافين_بوم_بوم": "pymaven.pom.Pom",
    "بيمافين_بوم_بوم_بارس": "pymaven.pom.Pom.parse",
    "بيمافين_بوم_بوم_بيك_فيرسيون": "pymaven.pom.Pom.pick_version",
    "بيمافين_بوم_بوم_تكرار_بويلد_ديبيندينسيس": "pymaven.pom.Pom.iter_build_dependencies",
    "بيمافين_بوم_بوم_تكرار_ديبيندينسيس": "pymaven.pom.Pom.iter_dependencies",
    "بيمافين_بوم_بوم_جلب_بويلد_ديبيندينسيس": "pymaven.pom.Pom.get_build_dependencies",
    "بيمافين_بوم_بوم_جلب_ديبيندينسيس": "pymaven.pom.Pom.get_dependencies",
    "بيمافين_بوم_بوم_فرومسترينج": "pymaven.pom.Pom.fromstring",
    "بيمافين_بوم_ستريب_ناميسباك": "pymaven.pom.strip_namespace",
    "بيمافين_فيرسيونينج_ريستريكتيون": "pymaven.versioning.Restriction",
    "بيمافين_فيرسيونينج_ريستريكتيون_فرومسترينج": "pymaven.versioning.Restriction.fromstring",
    "بيمافين_فيرسيونينج_فيرسيون": "pymaven.versioning.Version",
    "بيمافين_فيرسيونينج_فيرسيون_فرومسترينج": "pymaven.versioning.Version.fromstring",
    "بيمافين_فيرسيونينج_فيرسيون_مدى": "pymaven.versioning.VersionRange",
    "بيمافين_فيرسيونينج_فيرسيون_مدى_ريستريكت": "pymaven.versioning.VersionRange.restrict",
    "بيمافين_فيرسيونينج_فيرسيون_مدى_طابق_فيرسيون": "pymaven.versioning.VersionRange.match_version",
    "بيمافين_فيرسيونينج_فيرسيون_مدى_فروم_فيرسيون": "pymaven.versioning.VersionRange.from_version",
    "بيمافين_فيرسيونينج_فيرسيون_مدى_فرومسترينج": "pymaven.versioning.VersionRange.fromstring",
    "بيمافين_فيرسيونينج_قائمة_2_صف": "pymaven.versioning.list2tuple",
    "بيمافين_كلينت_ذاكرة_مؤقتة": "pymaven.client.Cache",
    "بيمافين_كلينت_ذاكرة_مؤقتة_جلب": "pymaven.client.Cache.get",
    "بيمافين_كلينت_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "pymaven.client.Cache.cache",
    "بيمافين_كلينت_ستروكت": "pymaven.client.Struct",
    "بيمافين_كلينت_ستروكت_تكرار_كونتينت": "pymaven.client.Struct.iter_content",
    "بيمافين_كلينت_لوكال_ريبوسيتوري": "pymaven.client.LocalRepository",
    "بيمافين_كلينت_مافين_كلينت": "pymaven.client.MavenClient",
    "بيمافين_كلينت_مافين_كلينت_جد_ارتيفاكتس": "pymaven.client.MavenClient.find_artifacts",
    "بيمافين_كلينت_مافين_كلينت_جلب_ارتيفاكت": "pymaven.client.MavenClient.get_artifact",
    "بيمافين_كلينت_مافين_كلينت_جلب_ميتاداتا": "pymaven.client.MavenClient.get_metadata",
    "بيمافين_كلينت_مجرد_ريبوسيتوري": "pymaven.client.AbstractRepository",
    "بيمافين_كلينت_مجرد_ريبوسيتوري_افتح": "pymaven.client.AbstractRepository.open",
    "بيمافين_كلينت_مجرد_ريبوسيتوري_جلب_فيرسيونس": "pymaven.client.AbstractRepository.get_versions",
    "بيمافين_كلينت_مجرد_ريبوسيتوري_ليستدير": "pymaven.client.AbstractRepository.listdir",
    "بيمافين_كلينت_مجرد_ريبوسيتوري_يكسيستس": "pymaven.client.AbstractRepository.exists",
    "بيمافين_كلينت_هتب_ريبوسيتوري": "pymaven.client.HttpRepository",
    "بيمافين_كونستانتس_جلب_فيرسيون": "pymaven.constants.get_version",
    "بيمافين_وتيلس_بارس_ساورك": "pymaven.utils.parse_source",
    "بيمافين_وتيلس_حشو": "pymaven.utils.pad",
    "بيمافين_وتيلس_كمب": "pymaven.utils.cmp",
    "بيمافين_وتيلس_ميمويز": "pymaven.utils.memoize",
    "بيمافين_وتيلس_ورلجوين": "pymaven.utils.urljoin",
    "بيمافين_يرورس_ارتيفاكت_بارس_خطأ": "pymaven.errors.ArtifactParseError",
    "بيمافين_يرورس_بارس_خطأ": "pymaven.errors.ParseError",
    "بيمافين_يرورس_بيمافين_خطأ": "pymaven.errors.PymavenError",
    "بيمافين_يرورس_ريبوسيتوري_خطأ": "pymaven.errors.RepositoryError",
    "بيمافين_يرورس_ريستريكتيون_بارس_خطأ": "pymaven.errors.RestrictionParseError",
    "بيمافين_يرورس_فيرسيون_مدى_بارس_خطأ": "pymaven.errors.VersionRangeParseError",
    "بيمافين_يرورس_كلينت_خطأ": "pymaven.errors.ClientError",
    "بيمافين_يرورس_ميسينج_ارتيفاكت_خطأ": "pymaven.errors.MissingArtifactError",
    "بيمافين_يرورس_ميسينج_مسار_خطأ": "pymaven.errors.MissingPathError",
}

PYMAVEN_PATCH_CONSTS = {
    "بيمافين_بوم_EMPTY_POM": "pymaven.pom.EMPTY_POM",
    "بيمافين_فيرسيونينج_يكسكلوسيف_CLOSE": "pymaven.versioning.EXCLUSIVE_CLOSE",
    "بيمافين_فيرسيونينج_يكسكلوسيف_OPEN": "pymaven.versioning.EXCLUSIVE_OPEN",
    "بيمافين_فيرسيونينج_ينكلوسيف_CLOSE": "pymaven.versioning.INCLUSIVE_CLOSE",
    "بيمافين_فيرسيونينج_ينكلوسيف_OPEN": "pymaven.versioning.INCLUSIVE_OPEN",
}

IMPORT_MODULES = ['pymaven', 'pymaven.artifact', 'pymaven.client', 'pymaven.constants', 'pymaven.errors', 'pymaven.pom', 'pymaven.utils', 'pymaven.versioning']
IMPORT_CHECK = r"(?<![\w.])(?:pymaven)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMAVEN_PATCH_HELP = [
    "# pymaven_patch - مكتبة pymaven للغة APL",
]

_PYMAVEN_PATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymaven_patch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMAVEN_PATCH_CONSTS:
        return PYMAVEN_PATCH_CONSTS[word]
    if word in PYMAVEN_PATCH_FUNCS:
        return PYMAVEN_PATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMAVEN_PATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMAVEN_PATCH_TOKEN.sub(_pymaven_patch_replace, text)
