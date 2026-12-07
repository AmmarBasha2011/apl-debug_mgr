# مكتبة debug_mgr للغة APL

مكتبة debug_mgr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `debug_mgr`.

## التثبيت

```
عمار مكتبة تحميل debug_mgr
```

أو من داخل مشروعك:

```apl
استورد debug_mgr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `debug_mgr`، فلازم تكون متسطبة:

```
pip install debug-mgr
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 14، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبوج_مجر_بكج_معلومات` | `debug_mgr.PkgInfo` | دالة |
| `ديبوج_مجر_بكج_معلومات_جلب_ديبس` | `debug_mgr.PkgInfo.getDeps` | دالة |
| `ديبوج_مجر_بكج_معلومات_جلب_ليب_ديرس` | `debug_mgr.PkgInfo.getLibDirs` | دالة |
| `ديبوج_مجر_بكج_معلومات_جلب_ليبس` | `debug_mgr.PkgInfo.getLibs` | دالة |
| `ديبوج_مجر_بكج_معلومات_جلب_ينك_ديرس` | `debug_mgr.PkgInfo.getIncDirs` | دالة |
| `ديبوج_مجر_جلب_ديبس` | `debug_mgr.get_deps` | دالة |
| `ديبوج_مجر_جلب_ليبديرس` | `debug_mgr.get_libdirs` | دالة |
| `ديبوج_مجر_جلب_ليبس` | `debug_mgr.get_libs` | دالة |
| `ديبوج_مجر_جلب_ينكديرس` | `debug_mgr.get_incdirs` | دالة |
| `ديبوج_مجر_كور_ديبوج_مجر` | `debug_mgr.core.DebugMgr` | دالة |
| `ديبوج_مجر_كور_ديبوج_مجر_ينابل` | `debug_mgr.core.DebugMgr.enable` | دالة |
| `ديبوج_مجر_كور_فاكتوري` | `debug_mgr.core.Factory` | دالة |
| `ديبوج_مجر_كور_فاكتوري_جلب_ديبوج_مجر` | `debug_mgr.core.Factory.getDebugMgr` | دالة |
| `ديبوج_مجر_كور_فاكتوري_ينست` | `debug_mgr.core.Factory.inst` | دالة |
