Last updated: 2026-12-05

# مكتبة oslo_cache للغة APL

مكتبة oslo_cache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_cache`.

## التثبيت

```
عمار مكتبة تحميل oslo_cache
```

أو من داخل مشروعك:

```apl
استورد oslo_cache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_cache`، فلازم تكون متسطبة:

```
pip install oslo.cache
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 22، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_ذاكرة_مؤقتة_استثناء_كونفيجوراتيون_خطأ` | `oslo_cache.exception.ConfigurationError` | دالة |
| `وسلو_ذاكرة_مؤقتة_استثناء_كويوي_يمبتي` | `oslo_cache.exception.QueueEmpty` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند` | `oslo_cache.backends.dictionary.DictCacheBackend` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_احذف` | `oslo_cache.backends.dictionary.DictCacheBackend.delete` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_احذف_مولتي` | `oslo_cache.backends.dictionary.DictCacheBackend.delete_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_جلب` | `oslo_cache.backends.dictionary.DictCacheBackend.get` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_جلب_مولتي` | `oslo_cache.backends.dictionary.DictCacheBackend.get_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_ضبط` | `oslo_cache.backends.dictionary.DictCacheBackend.set` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_ديكتيوناري_قاموس_ذاكرة_مؤقتة_باكيند_ضبط_مولتي` | `oslo_cache.backends.dictionary.DictCacheBackend.set_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_احذف` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.delete` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_احذف_مولتي` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.delete_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_جلب` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.get` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_جلب_مولتي` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.get_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_ضبط` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.set` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_ضبط_مولتي` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.set_multi` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_إنشاء_ريجيون` | `oslo_cache.core.create_region` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_جلب_ميمويزاتيون_مزخرف` | `oslo_cache.core.get_memoization_decorator` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_فونكتيون_مفتاح_جينيراتور` | `oslo_cache.core.function_key_generator` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_كوارج_فونكتيون_مفتاح_جينيراتور` | `oslo_cache.core.kwarg_function_key_generator` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_كونفيجور` | `oslo_cache.core.configure` | دالة |
| `وسلو_ذاكرة_مؤقتة_كور_كونفيجور_ذاكرة_مؤقتة_ريجيون` | `oslo_cache.core.configure_cache_region` | دالة |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_HOST` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_HOST` | ثابت |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_PORT` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_PORT` | ثابت |
| `وسلو_ذاكرة_مؤقتة_باكيندس_يتكد_3_جو_يتكد_3_جو_ذاكرة_مؤقتة_باكيند_افتراضي_مهلة` | `oslo_cache.backends.etcd3gw.Etcd3gwCacheBackend.DEFAULT_TIMEOUT` | ثابت |
