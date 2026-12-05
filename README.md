# مكتبة streaming_form_data للغة APL

مكتبة streaming_form_data للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `streaming_form_data`.

## التثبيت

```
عمار مكتبة تحميل streaming_form_data
```

أو من داخل مشروعك:

```apl
استورد streaming_form_data
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `streaming_form_data`، فلازم تكون متسطبة:

```
pip install streaming-form-data
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 75، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستريمينج_فورم_بيانات_بارسير_بارس_فيليد_استثناء` | `streaming_form_data.parser.ParseFailedException` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_بارس_كونتينت_باونداري` | `streaming_form_data.parser.parse_content_boundary` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير` | `streaming_form_data.parser.StreamingFormDataParser` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_اداتا_ريسيفيد` | `streaming_form_data.parser.StreamingFormDataParser.adata_received` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_بيانات_ريسيفيد` | `streaming_form_data.parser.StreamingFormDataParser.data_received` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_ريجيستير` | `streaming_form_data.parser.StreamingFormDataParser.register` | دالة |
| `ستريمينج_فورم_بيانات_بارسير_ونيكسبيكتيد_جزء_استثناء` | `streaming_form_data.parser.UnexpectedPartException` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت` | `streaming_form_data.targets.CSVTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_اسحب_أسطر` | `streaming_form_data.targets.CSVTarget.pop_lines` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_جلب_أسطر` | `streaming_form_data.targets.CSVTarget.get_lines` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.CSVTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.CSVTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_GCS_تارجيت` | `streaming_form_data.targets.GCSTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت` | `streaming_form_data.targets.SHA256Target` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.SHA256Target.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.SHA256Target.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_S_3_تارجيت` | `streaming_form_data.targets.S3Target` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت` | `streaming_form_data.targets.BaseTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_اداتا_ريسيفيد` | `streaming_form_data.targets.BaseTarget.adata_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_استارت` | `streaming_form_data.targets.BaseTarget.astart` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_افينيش` | `streaming_form_data.targets.BaseTarget.afinish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_بدء` | `streaming_form_data.targets.BaseTarget.start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_بيانات_ريسيفيد` | `streaming_form_data.targets.BaseTarget.data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_ضبط_مولتيبارت_فيلينام` | `streaming_form_data.targets.BaseTarget.set_multipart_filename` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_ضبط_مولتيبارت_كونتينت_نوع` | `streaming_form_data.targets.BaseTarget.set_multipart_content_type` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بدء` | `streaming_form_data.targets.BaseTarget.on_start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بدء_اسينك` | `streaming_form_data.targets.BaseTarget.on_start_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.BaseTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.BaseTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_فينيش` | `streaming_form_data.targets.BaseTarget.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_فينيش_اسينك` | `streaming_form_data.targets.BaseTarget.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_فينيش` | `streaming_form_data.targets.BaseTarget.finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت` | `streaming_form_data.targets.DirectoryTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بدء` | `streaming_form_data.targets.DirectoryTarget.on_start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بدء_اسينك` | `streaming_form_data.targets.DirectoryTarget.on_start_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.DirectoryTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.DirectoryTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_فينيش` | `streaming_form_data.targets.DirectoryTarget.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_فينيش_اسينك` | `streaming_form_data.targets.DirectoryTarget.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت` | `streaming_form_data.targets.SmartOpenTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بدء` | `streaming_form_data.targets.SmartOpenTarget.on_start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بدء_اسينك` | `streaming_form_data.targets.SmartOpenTarget.on_start_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.SmartOpenTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.SmartOpenTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_فينيش` | `streaming_form_data.targets.SmartOpenTarget.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_فينيش_اسينك` | `streaming_form_data.targets.SmartOpenTarget.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت` | `streaming_form_data.targets.ListTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.ListTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.ListTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_فينيش` | `streaming_form_data.targets.ListTarget.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_فينيش_اسينك` | `streaming_form_data.targets.ListTarget.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت` | `streaming_form_data.targets.ValueTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.ValueTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.ValueTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت` | `streaming_form_data.targets.FileTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بدء` | `streaming_form_data.targets.FileTarget.on_start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بدء_اسينك` | `streaming_form_data.targets.FileTarget.on_start_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.FileTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.FileTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_فينيش` | `streaming_form_data.targets.FileTarget.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_فينيش_اسينك` | `streaming_form_data.targets.FileTarget.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس` | `streaming_form_data.targets.MultipleTargets` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_ضبط_مولتيبارت_فيلينام` | `streaming_form_data.targets.MultipleTargets.set_multipart_filename` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_ضبط_مولتيبارت_كونتينت_نوع` | `streaming_form_data.targets.MultipleTargets.set_multipart_content_type` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بدء` | `streaming_form_data.targets.MultipleTargets.on_start` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بدء_اسينك` | `streaming_form_data.targets.MultipleTargets.on_start_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.MultipleTargets.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.MultipleTargets.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_فينيش` | `streaming_form_data.targets.MultipleTargets.on_finish` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_فينيش_اسينك` | `streaming_form_data.targets.MultipleTargets.on_finish_async` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت` | `streaming_form_data.targets.NullTarget` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت_عند_بيانات_ريسيفيد` | `streaming_form_data.targets.NullTarget.on_data_received` | دالة |
| `ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت_عند_بيانات_ريسيفيد_اسينك` | `streaming_form_data.targets.NullTarget.on_data_received_async` | دالة |
| `ستريمينج_فورم_بيانات_فاليداتورس_أقصى_حجم_فاليداتور` | `streaming_form_data.validators.MaxSizeValidator` | دالة |
| `ستريمينج_فورم_بيانات_فاليداتورس_فاليداتيون_خطأ` | `streaming_form_data.validators.ValidationError` | دالة |
