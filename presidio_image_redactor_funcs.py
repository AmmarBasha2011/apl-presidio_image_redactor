"""مولّد تلقائياً — مكتبة presidio_image_redactor لـ APL.

مكتبة presidio_image_redactor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية presidio_image_redactor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRESIDIO_IMAGE_REDACTOR_FUNCS = {
    "بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور": "presidio_image_redactor.bbox.BboxProcessor",
    "بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_احذف_بوكس_بادينج": "presidio_image_redactor.bbox.BboxProcessor.remove_bbox_padding",
    "بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_جلب_بوكسيس_فروم_اناليزير_ريسولتس": "presidio_image_redactor.bbox.BboxProcessor.get_bboxes_from_analyzer_results",
    "بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_جلب_بوكسيس_فروم_وكر_ريسولتس": "presidio_image_redactor.bbox.BboxProcessor.get_bboxes_from_ocr_results",
    "بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_طابق_ويث_ساورك": "presidio_image_redactor.bbox.BboxProcessor.match_with_source",
    "بريسيديو_يماج_ريداكتور_تيسيراكت_وكر_تيسيراكت_OCR": "presidio_image_redactor.tesseract_ocr.TesseractOCR",
    "بريسيديو_يماج_ريداكتور_تيسيراكت_وكر_تيسيراكت_OCR_بيرفورم_وكر": "presidio_image_redactor.tesseract_ocr.TesseractOCR.perform_ocr",
    "بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR": "presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR",
    "بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_اناليز_دوكومينت": "presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.analyze_document",
    "بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_بيرفورم_وكر": "presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.perform_ocr",
    "بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_جلب_يمجبيتيس": "presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.get_imgbytes",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين": "presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_فيريفي_ديكوم_ينستانك": "presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.verify_dicom_instance",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_كالكولات_بريسيسيون": "presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.calculate_precision",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_كالكولات_ريكال": "presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.calculate_recall",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_يفال_ديكوم_ينستانك": "presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.eval_dicom_instance",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_اوجمينت_كلمة": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.augment_word",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_اند_ريتورن_بوكس": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_and_return_bbox",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_فروم_ديريكتوري": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_from_directory",
    "بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_فروم_ملف": "presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_from_file",
    "بريسيديو_يماج_ريداكتور_وكر_OCR": "presidio_image_redactor.ocr.OCR",
    "بريسيديو_يماج_ريداكتور_وكر_OCR_بيرفورم_وكر": "presidio_image_redactor.ocr.OCR.perform_ocr",
    "بريسيديو_يماج_ريداكتور_وكر_OCR_جلب_نص_فروم_وكر_قاموس": "presidio_image_redactor.ocr.OCR.get_text_from_ocr_dict",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_أضف_كوستوم_بوكسيس": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.add_custom_bboxes",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_احذف_سباك_بوكسيس": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.remove_space_boxes",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_اناليز": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.analyze",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_ثريشولد_وكر_نتيجة": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.threshold_ocr_result",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_جلب_بي_بوكسيس": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.get_pii_bboxes",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_طبّق_اناليزير_ريسولتس_إلى_باوندينج_بوكسيس": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.map_analyzer_results_to_bounding_boxes",
    "بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_فيج_2_يمج": "presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.fig2img",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_بيلاتيرال_صفّي": "presidio_image_redactor.image_processing_engine.BilateralFilter",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_بيلاتيرال_صفّي_بريبروسيس_يماج": "presidio_image_redactor.image_processing_engine.BilateralFilter.preprocess_image",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_سيجمينتيد_ادابتيف_ثريشولد": "presidio_image_redactor.image_processing_engine.SegmentedAdaptiveThreshold",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_سيجمينتيد_ادابتيف_ثريشولد_بريبروسيس_يماج": "presidio_image_redactor.image_processing_engine.SegmentedAdaptiveThreshold.preprocess_image",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_كونتراست_سيجمينتيد_يماج_ينهانسير": "presidio_image_redactor.image_processing_engine.ContrastSegmentedImageEnhancer",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_كونتراست_سيجمينتيد_يماج_ينهانسير_بريبروسيس_يماج": "presidio_image_redactor.image_processing_engine.ContrastSegmentedImageEnhancer.preprocess_image",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور": "presidio_image_redactor.image_processing_engine.ImagePreprocessor",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور_بريبروسيس_يماج": "presidio_image_redactor.image_processing_engine.ImagePreprocessor.preprocess_image",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور_كونفيرت_يماج_إلى_اري": "presidio_image_redactor.image_processing_engine.ImagePreprocessor.convert_image_to_array",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_ريسكالينج": "presidio_image_redactor.image_processing_engine.ImageRescaling",
    "بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_ريسكالينج_بريبروسيس_يماج": "presidio_image_redactor.image_processing_engine.ImageRescaling.preprocess_image",
    "بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_فيج_2_يمج": "presidio_image_redactor.image_pii_verify_engine.fig2img",
    "بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_يماج_بي_فيريفي_ينجين": "presidio_image_redactor.image_pii_verify_engine.ImagePiiVerifyEngine",
    "بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_يماج_بي_فيريفي_ينجين_فيريفي": "presidio_image_redactor.image_pii_verify_engine.ImagePiiVerifyEngine.verify",
    "بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين": "presidio_image_redactor.image_redactor_engine.ImageRedactorEngine",
    "بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين_ريداكت": "presidio_image_redactor.image_redactor_engine.ImageRedactorEngine.redact",
    "بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين_ريداكت_اند_ريتورن_بوكس": "presidio_image_redactor.image_redactor_engine.ImageRedactorEngine.redact_and_return_bbox",
    "بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_جلب_جسون_بيانات": "presidio_image_redactor.entities.api_request_convertor.get_json_data",
    "بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_كولور_فيل_نص_إلى_قيمة": "presidio_image_redactor.entities.api_request_convertor.color_fill_string_to_value",
    "بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_يماج_إلى_بيت_اري": "presidio_image_redactor.entities.api_request_convertor.image_to_byte_array",
    "بريسيديو_يماج_ريداكتور_ينتيتيس_يماج_ريكوجنيزير_نتيجة_يماج_ريكوجنيزير_نتيجة": "presidio_image_redactor.entities.image_recognizer_result.ImageRecognizerResult",
    "بريسيديو_يماج_ريداكتور_ينتيتيس_ينفاليد_استثناء_ينفاليد_بارام_خطأ": "presidio_image_redactor.entities.invalid_exception.InvalidParamError",
}

PRESIDIO_IMAGE_REDACTOR_CONSTS = {
    "بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_TYPE_تشيكينج": "presidio_image_redactor.document_intelligence_ocr.TYPE_CHECKING",
}

IMPORT_MODULES = ['presidio_image_redactor', 'presidio_image_redactor.bbox', 'presidio_image_redactor.dicom_image_pii_verify_engine', 'presidio_image_redactor.dicom_image_redactor_engine', 'presidio_image_redactor.document_intelligence_ocr', 'presidio_image_redactor.entities.api_request_convertor', 'presidio_image_redactor.entities.image_recognizer_result', 'presidio_image_redactor.entities.invalid_exception', 'presidio_image_redactor.image_analyzer_engine', 'presidio_image_redactor.image_pii_verify_engine', 'presidio_image_redactor.image_processing_engine', 'presidio_image_redactor.image_redactor_engine', 'presidio_image_redactor.ocr', 'presidio_image_redactor.tesseract_ocr']
IMPORT_CHECK = r"(?<![\w.])(?:presidio_image_redactor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRESIDIO_IMAGE_REDACTOR_HELP = [
    "# presidio_image_redactor - مكتبة presidio_image_redactor للغة APL",
]

_PRESIDIO_IMAGE_REDACTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _presidio_image_redactor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRESIDIO_IMAGE_REDACTOR_CONSTS:
        return PRESIDIO_IMAGE_REDACTOR_CONSTS[word]
    if word in PRESIDIO_IMAGE_REDACTOR_FUNCS:
        return PRESIDIO_IMAGE_REDACTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRESIDIO_IMAGE_REDACTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRESIDIO_IMAGE_REDACTOR_TOKEN.sub(_presidio_image_redactor_replace, text)
