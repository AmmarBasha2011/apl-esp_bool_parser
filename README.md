Last updated: 2026-12-06

# مكتبة esp_bool_parser للغة APL

مكتبة esp_bool_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_bool_parser`.

## التثبيت

```
عمار مكتبة تحميل esp_bool_parser
```

أو من داخل مشروعك:

```apl
استورد esp_bool_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esp_bool_parser`، فلازم تكون متسطبة:

```
pip install esp-bool-parser
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 28، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسب_منطقي_بارسير_سوك_هيدير_بارس_ديفين` | `esp_bool_parser.soc_header.parse_define` | دالة |
| `يسب_منطقي_بارسير_سوك_هيدير_جلب_ديفينيس` | `esp_bool_parser.soc_header.get_defines` | دالة |
| `يسب_منطقي_بارسير_سوك_هيدير_سوك_هيدير` | `esp_bool_parser.soc_header.SocHeader` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_بارس_منطقي_يكسبر` | `esp_bool_parser.bool_parser.parse_bool_expr` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_تشيب_اتر` | `esp_bool_parser.bool_parser.ChipAttr` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_تشيب_اتر_جلب_قيمة` | `esp_bool_parser.bool_parser.ChipAttr.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_ريجيستير_اديتيون_اتريبوت` | `esp_bool_parser.bool_parser.register_addition_attribute` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_ستمت` | `esp_bool_parser.bool_parser.Stmt` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_ستمت_جلب_قيمة` | `esp_bool_parser.bool_parser.Stmt.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_قائمة` | `esp_bool_parser.bool_parser.List_` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_قائمة_جلب_قيمة` | `esp_bool_parser.bool_parser.List_.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_اند` | `esp_bool_parser.bool_parser.BoolAnd` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_اند_جلب_قيمة` | `esp_bool_parser.bool_parser.BoolAnd.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ستمت` | `esp_bool_parser.bool_parser.BoolStmt` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ستمت_جلب_قيمة` | `esp_bool_parser.bool_parser.BoolStmt.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ور` | `esp_bool_parser.bool_parser.BoolOr` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_ور_جلب_قيمة` | `esp_bool_parser.bool_parser.BoolOr.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_منطقي_يكسبر` | `esp_bool_parser.bool_parser.BoolExpr` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_نص` | `esp_bool_parser.bool_parser.String` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_نص_جلب_قيمة` | `esp_bool_parser.bool_parser.String.get_value` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_ينتيجير` | `esp_bool_parser.bool_parser.Integer` | دالة |
| `يسب_منطقي_بارسير_منطقي_بارسير_ينتيجير_جلب_قيمة` | `esp_bool_parser.bool_parser.Integer.get_value` | دالة |
| `يسب_منطقي_بارسير_وتيلس_إلى_فيرسيون` | `esp_bool_parser.utils.to_version` | دالة |
| `يسب_منطقي_بارسير_وتيلس_ب_بارس_نص` | `esp_bool_parser.utils.pp_parse_string` | دالة |
| `يسب_منطقي_بارسير_وتيلس_ب_ضبط_بارس_اكتيون` | `esp_bool_parser.utils.pp_set_parse_action` | دالة |
| `يسب_منطقي_بارسير_وتيلس_كسول_حمّل` | `esp_bool_parser.utils.lazy_load` | دالة |
| `يسب_منطقي_بارسير_وتيلس_ينفاليد_يف_كلاوس` | `esp_bool_parser.utils.InvalidIfClause` | دالة |
| `يسب_منطقي_بارسير_وتيلس_ينفاليد_ينبوت` | `esp_bool_parser.utils.InvalidInput` | دالة |
| `يسب_منطقي_بارسير_سوك_هيدير_IDF_PATH` | `esp_bool_parser.soc_header.IDF_PATH` | ثابت |
| `يسب_منطقي_بارسير_سوك_هيدير_سوك_هيدير_CAPS_هيدير_فيليباتيرن` | `esp_bool_parser.soc_header.SocHeader.CAPS_HEADER_FILEPATTERN` | ثابت |
| `يسب_منطقي_بارسير_كونستانتس_IDF_PATH` | `esp_bool_parser.constants.IDF_PATH` | ثابت |
| `يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_MAJOR` | `esp_bool_parser.constants.IDF_VERSION_MAJOR` | ثابت |
| `يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_MINOR` | `esp_bool_parser.constants.IDF_VERSION_MINOR` | ثابت |
| `يسب_منطقي_بارسير_كونستانتس_IDF_فيرسيون_PATCH` | `esp_bool_parser.constants.IDF_VERSION_PATCH` | ثابت |
