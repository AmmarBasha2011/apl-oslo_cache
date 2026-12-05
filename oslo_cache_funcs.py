"""مولّد تلقائياً — مكتبة oslo_cache لـ APL.

مكتبة oslo_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_CACHE_FUNCS = {
    "وسلو_ذاكرة_مؤقتة_استثناء_كونفيجوراتيون_خطأ": "oslo_cache.exception.ConfigurationError",
    "وسلو_ذاكرة_مؤقتة_استثناء_كويوي_يمبتي": "oslo_cache.exception.QueueEmpty",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند": "oslo_cache.backends.dictionary.DictCacheBackend",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_احذف": "oslo_cache.backends.dictionary.DictCacheBackend.delete",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_احذف_مولتي": "oslo_cache.backends.dictionary.DictCacheBackend.delete_multi",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_جلب": "oslo_cache.backends.dictionary.DictCacheBackend.get",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_جلب_مولتي": "oslo_cache.backends.dictionary.DictCacheBackend.get_multi",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_ضبط": "oslo_cache.backends.dictionary.DictCacheBackend.set",
    "وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_ضبط_مولتي": "oslo_cache.backends.dictionary.DictCacheBackend.set_multi",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_احذف": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.delete",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_احذف_مولتي": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.delete_multi",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_جلب": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.get",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_جلب_مولتي": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.get_multi",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_ضبط": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.set",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_ضبط_مولتي": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.set_multi",
    "وسلو_ذاكرة_مؤقتة_كور_إنشاء_ريجيون": "oslo_cache.core.create_region",
    "وسلو_ذاكرة_مؤقتة_كور_جلب_ميمويزاتيون_مزخرف": "oslo_cache.core.get_memoization_decorator",
    "وسلو_ذاكرة_مؤقتة_كور_فونكتيون_مفتاح_جينيراتور": "oslo_cache.core.function_key_generator",
    "وسلو_ذاكرة_مؤقتة_كور_كوارج_فونكتيون_مفتاح_جينيراتور": "oslo_cache.core.kwarg_function_key_generator",
    "وسلو_ذاكرة_مؤقتة_كور_كونفيجور": "oslo_cache.core.configure",
    "وسلو_ذاكرة_مؤقتة_كور_كونفيجور_ذاكرة_مؤقتة_ريجيون": "oslo_cache.core.configure_cache_region",
}

OSLO_CACHE_CONSTS = {
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_HOST": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_HOST",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_PORT": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_PORT",
    "وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_مهلة": "oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['oslo_cache', 'oslo_cache.backends.dictionary', 'oslo_cache.backends.etcd3gw', 'oslo_cache.core', 'oslo_cache.exception']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_CACHE_HELP = [
    "# oslo_cache - مكتبة oslo_cache للغة APL",
]

_OSLO_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_CACHE_CONSTS:
        return OSLO_CACHE_CONSTS[word]
    if word in OSLO_CACHE_FUNCS:
        return OSLO_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_CACHE_TOKEN.sub(_oslo_cache_replace, text)
