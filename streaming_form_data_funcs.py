"""مولّد تلقائياً — مكتبة streaming_form_data لـ APL.

مكتبة streaming_form_data للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية streaming_form_data، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAMING_FORM_DATA_FUNCS = {
    "ستريمينج_فورم_بيانات_بارسير_بارس_فيليد_استثناء": "streaming_form_data.parser.ParseFailedException",
    "ستريمينج_فورم_بيانات_بارسير_بارس_كونتينت_باونداري": "streaming_form_data.parser.parse_content_boundary",
    "ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير": "streaming_form_data.parser.StreamingFormDataParser",
    "ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_اداتا_ريسيفيد": "streaming_form_data.parser.StreamingFormDataParser.adata_received",
    "ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_بيانات_ريسيفيد": "streaming_form_data.parser.StreamingFormDataParser.data_received",
    "ستريمينج_فورم_بيانات_بارسير_ستريمينج_فورم_بيانات_بارسير_ريجيستير": "streaming_form_data.parser.StreamingFormDataParser.register",
    "ستريمينج_فورم_بيانات_بارسير_ونيكسبيكتيد_جزء_استثناء": "streaming_form_data.parser.UnexpectedPartException",
    "ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت": "streaming_form_data.targets.CSVTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_اسحب_أسطر": "streaming_form_data.targets.CSVTarget.pop_lines",
    "ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_جلب_أسطر": "streaming_form_data.targets.CSVTarget.get_lines",
    "ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.CSVTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_CSV_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.CSVTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_GCS_تارجيت": "streaming_form_data.targets.GCSTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت": "streaming_form_data.targets.SHA256Target",
    "ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.SHA256Target.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_SHA_256_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.SHA256Target.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_S_3_تارجيت": "streaming_form_data.targets.S3Target",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت": "streaming_form_data.targets.BaseTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_اداتا_ريسيفيد": "streaming_form_data.targets.BaseTarget.adata_received",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_استارت": "streaming_form_data.targets.BaseTarget.astart",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_افينيش": "streaming_form_data.targets.BaseTarget.afinish",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_بدء": "streaming_form_data.targets.BaseTarget.start",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_بيانات_ريسيفيد": "streaming_form_data.targets.BaseTarget.data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_ضبط_مولتيبارت_فيلينام": "streaming_form_data.targets.BaseTarget.set_multipart_filename",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_ضبط_مولتيبارت_كونتينت_نوع": "streaming_form_data.targets.BaseTarget.set_multipart_content_type",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بدء": "streaming_form_data.targets.BaseTarget.on_start",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بدء_اسينك": "streaming_form_data.targets.BaseTarget.on_start_async",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.BaseTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.BaseTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_فينيش": "streaming_form_data.targets.BaseTarget.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_عند_فينيش_اسينك": "streaming_form_data.targets.BaseTarget.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_أساس_تارجيت_فينيش": "streaming_form_data.targets.BaseTarget.finish",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت": "streaming_form_data.targets.DirectoryTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بدء": "streaming_form_data.targets.DirectoryTarget.on_start",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بدء_اسينك": "streaming_form_data.targets.DirectoryTarget.on_start_async",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.DirectoryTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.DirectoryTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_فينيش": "streaming_form_data.targets.DirectoryTarget.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_ديريكتوري_تارجيت_عند_فينيش_اسينك": "streaming_form_data.targets.DirectoryTarget.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت": "streaming_form_data.targets.SmartOpenTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بدء": "streaming_form_data.targets.SmartOpenTarget.on_start",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بدء_اسينك": "streaming_form_data.targets.SmartOpenTarget.on_start_async",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.SmartOpenTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.SmartOpenTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_فينيش": "streaming_form_data.targets.SmartOpenTarget.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_سمارت_افتح_تارجيت_عند_فينيش_اسينك": "streaming_form_data.targets.SmartOpenTarget.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت": "streaming_form_data.targets.ListTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.ListTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.ListTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_فينيش": "streaming_form_data.targets.ListTarget.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_قائمة_تارجيت_عند_فينيش_اسينك": "streaming_form_data.targets.ListTarget.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت": "streaming_form_data.targets.ValueTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.ValueTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_قيمة_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.ValueTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت": "streaming_form_data.targets.FileTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بدء": "streaming_form_data.targets.FileTarget.on_start",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بدء_اسينك": "streaming_form_data.targets.FileTarget.on_start_async",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.FileTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.FileTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_فينيش": "streaming_form_data.targets.FileTarget.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_ملف_تارجيت_عند_فينيش_اسينك": "streaming_form_data.targets.FileTarget.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس": "streaming_form_data.targets.MultipleTargets",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_ضبط_مولتيبارت_فيلينام": "streaming_form_data.targets.MultipleTargets.set_multipart_filename",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_ضبط_مولتيبارت_كونتينت_نوع": "streaming_form_data.targets.MultipleTargets.set_multipart_content_type",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بدء": "streaming_form_data.targets.MultipleTargets.on_start",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بدء_اسينك": "streaming_form_data.targets.MultipleTargets.on_start_async",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بيانات_ريسيفيد": "streaming_form_data.targets.MultipleTargets.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.MultipleTargets.on_data_received_async",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_فينيش": "streaming_form_data.targets.MultipleTargets.on_finish",
    "ستريمينج_فورم_بيانات_تارجيتس_مولتيبل_تارجيتس_عند_فينيش_اسينك": "streaming_form_data.targets.MultipleTargets.on_finish_async",
    "ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت": "streaming_form_data.targets.NullTarget",
    "ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت_عند_بيانات_ريسيفيد": "streaming_form_data.targets.NullTarget.on_data_received",
    "ستريمينج_فورم_بيانات_تارجيتس_نول_تارجيت_عند_بيانات_ريسيفيد_اسينك": "streaming_form_data.targets.NullTarget.on_data_received_async",
    "ستريمينج_فورم_بيانات_فاليداتورس_أقصى_حجم_فاليداتور": "streaming_form_data.validators.MaxSizeValidator",
    "ستريمينج_فورم_بيانات_فاليداتورس_فاليداتيون_خطأ": "streaming_form_data.validators.ValidationError",
}

STREAMING_FORM_DATA_CONSTS = {
}

IMPORT_MODULES = ['streaming_form_data', 'streaming_form_data.parser', 'streaming_form_data.targets', 'streaming_form_data.validators']
IMPORT_CHECK = r"(?<![\w.])(?:streaming_form_data)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAMING_FORM_DATA_HELP = [
    "# streaming_form_data - مكتبة streaming_form_data للغة APL",
]

_STREAMING_FORM_DATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _streaming_form_data_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAMING_FORM_DATA_CONSTS:
        return STREAMING_FORM_DATA_CONSTS[word]
    if word in STREAMING_FORM_DATA_FUNCS:
        return STREAMING_FORM_DATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAMING_FORM_DATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAMING_FORM_DATA_TOKEN.sub(_streaming_form_data_replace, text)
