Last updated: 2026-12-11

# مكتبة presidio_image_redactor للغة APL

مكتبة presidio_image_redactor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `presidio_image_redactor`.

## التثبيت

```
عمار مكتبة تحميل presidio_image_redactor
```

أو من داخل مشروعك:

```apl
استورد presidio_image_redactor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `presidio_image_redactor`، فلازم تكون متسطبة:

```
pip install presidio-image-redactor
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 55، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور` | `presidio_image_redactor.bbox.BboxProcessor` | دالة |
| `بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_احذف_بوكس_بادينج` | `presidio_image_redactor.bbox.BboxProcessor.remove_bbox_padding` | دالة |
| `بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_جلب_بوكسيس_فروم_اناليزير_ريسولتس` | `presidio_image_redactor.bbox.BboxProcessor.get_bboxes_from_analyzer_results` | دالة |
| `بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_جلب_بوكسيس_فروم_وكر_ريسولتس` | `presidio_image_redactor.bbox.BboxProcessor.get_bboxes_from_ocr_results` | دالة |
| `بريسيديو_يماج_ريداكتور_بوكس_بوكس_بروسيسور_طابق_ويث_ساورك` | `presidio_image_redactor.bbox.BboxProcessor.match_with_source` | دالة |
| `بريسيديو_يماج_ريداكتور_تيسيراكت_وكر_تيسيراكت_OCR` | `presidio_image_redactor.tesseract_ocr.TesseractOCR` | دالة |
| `بريسيديو_يماج_ريداكتور_تيسيراكت_وكر_تيسيراكت_OCR_بيرفورم_وكر` | `presidio_image_redactor.tesseract_ocr.TesseractOCR.perform_ocr` | دالة |
| `بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR` | `presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR` | دالة |
| `بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_اناليز_دوكومينت` | `presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.analyze_document` | دالة |
| `بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_بيرفورم_وكر` | `presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.perform_ocr` | دالة |
| `بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_دوكومينت_ينتيليجينك_OCR_جلب_يمجبيتيس` | `presidio_image_redactor.document_intelligence_ocr.DocumentIntelligenceOCR.get_imgbytes` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين` | `presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_فيريفي_ديكوم_ينستانك` | `presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.verify_dicom_instance` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_كالكولات_بريسيسيون` | `presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.calculate_precision` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_كالكولات_ريكال` | `presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.calculate_recall` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_بي_فيريفي_ينجين_ديكوم_يماج_بي_فيريفي_ينجين_يفال_ديكوم_ينستانك` | `presidio_image_redactor.dicom_image_pii_verify_engine.DicomImagePiiVerifyEngine.eval_dicom_instance` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_اوجمينت_كلمة` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.augment_word` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_اند_ريتورن_بوكس` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_and_return_bbox` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_فروم_ديريكتوري` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_from_directory` | دالة |
| `بريسيديو_يماج_ريداكتور_ديكوم_يماج_ريداكتور_ينجين_ديكوم_يماج_ريداكتور_ينجين_ريداكت_فروم_ملف` | `presidio_image_redactor.dicom_image_redactor_engine.DicomImageRedactorEngine.redact_from_file` | دالة |
| `بريسيديو_يماج_ريداكتور_وكر_OCR` | `presidio_image_redactor.ocr.OCR` | دالة |
| `بريسيديو_يماج_ريداكتور_وكر_OCR_بيرفورم_وكر` | `presidio_image_redactor.ocr.OCR.perform_ocr` | دالة |
| `بريسيديو_يماج_ريداكتور_وكر_OCR_جلب_نص_فروم_وكر_قاموس` | `presidio_image_redactor.ocr.OCR.get_text_from_ocr_dict` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_أضف_كوستوم_بوكسيس` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.add_custom_bboxes` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_احذف_سباك_بوكسيس` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.remove_space_boxes` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_اناليز` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.analyze` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_ثريشولد_وكر_نتيجة` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.threshold_ocr_result` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_جلب_بي_بوكسيس` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.get_pii_bboxes` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_طبّق_اناليزير_ريسولتس_إلى_باوندينج_بوكسيس` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.map_analyzer_results_to_bounding_boxes` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_اناليزير_ينجين_يماج_اناليزير_ينجين_فيج_2_يمج` | `presidio_image_redactor.image_analyzer_engine.ImageAnalyzerEngine.fig2img` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_بيلاتيرال_صفّي` | `presidio_image_redactor.image_processing_engine.BilateralFilter` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_بيلاتيرال_صفّي_بريبروسيس_يماج` | `presidio_image_redactor.image_processing_engine.BilateralFilter.preprocess_image` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_سيجمينتيد_ادابتيف_ثريشولد` | `presidio_image_redactor.image_processing_engine.SegmentedAdaptiveThreshold` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_سيجمينتيد_ادابتيف_ثريشولد_بريبروسيس_يماج` | `presidio_image_redactor.image_processing_engine.SegmentedAdaptiveThreshold.preprocess_image` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_كونتراست_سيجمينتيد_يماج_ينهانسير` | `presidio_image_redactor.image_processing_engine.ContrastSegmentedImageEnhancer` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_كونتراست_سيجمينتيد_يماج_ينهانسير_بريبروسيس_يماج` | `presidio_image_redactor.image_processing_engine.ContrastSegmentedImageEnhancer.preprocess_image` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور` | `presidio_image_redactor.image_processing_engine.ImagePreprocessor` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور_بريبروسيس_يماج` | `presidio_image_redactor.image_processing_engine.ImagePreprocessor.preprocess_image` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_بريبروسيسور_كونفيرت_يماج_إلى_اري` | `presidio_image_redactor.image_processing_engine.ImagePreprocessor.convert_image_to_array` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_ريسكالينج` | `presidio_image_redactor.image_processing_engine.ImageRescaling` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بروسيسينج_ينجين_يماج_ريسكالينج_بريبروسيس_يماج` | `presidio_image_redactor.image_processing_engine.ImageRescaling.preprocess_image` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_فيج_2_يمج` | `presidio_image_redactor.image_pii_verify_engine.fig2img` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_يماج_بي_فيريفي_ينجين` | `presidio_image_redactor.image_pii_verify_engine.ImagePiiVerifyEngine` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_بي_فيريفي_ينجين_يماج_بي_فيريفي_ينجين_فيريفي` | `presidio_image_redactor.image_pii_verify_engine.ImagePiiVerifyEngine.verify` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين` | `presidio_image_redactor.image_redactor_engine.ImageRedactorEngine` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين_ريداكت` | `presidio_image_redactor.image_redactor_engine.ImageRedactorEngine.redact` | دالة |
| `بريسيديو_يماج_ريداكتور_يماج_ريداكتور_ينجين_يماج_ريداكتور_ينجين_ريداكت_اند_ريتورن_بوكس` | `presidio_image_redactor.image_redactor_engine.ImageRedactorEngine.redact_and_return_bbox` | دالة |
| `بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_جلب_جسون_بيانات` | `presidio_image_redactor.entities.api_request_convertor.get_json_data` | دالة |
| `بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_كولور_فيل_نص_إلى_قيمة` | `presidio_image_redactor.entities.api_request_convertor.color_fill_string_to_value` | دالة |
| `بريسيديو_يماج_ريداكتور_ينتيتيس_ابي_ريكويست_كونفيرتور_يماج_إلى_بيت_اري` | `presidio_image_redactor.entities.api_request_convertor.image_to_byte_array` | دالة |
| `بريسيديو_يماج_ريداكتور_ينتيتيس_يماج_ريكوجنيزير_نتيجة_يماج_ريكوجنيزير_نتيجة` | `presidio_image_redactor.entities.image_recognizer_result.ImageRecognizerResult` | دالة |
| `بريسيديو_يماج_ريداكتور_ينتيتيس_ينفاليد_استثناء_ينفاليد_بارام_خطأ` | `presidio_image_redactor.entities.invalid_exception.InvalidParamError` | دالة |
| `بريسيديو_يماج_ريداكتور_دوكومينت_ينتيليجينك_وكر_TYPE_تشيكينج` | `presidio_image_redactor.document_intelligence_ocr.TYPE_CHECKING` | ثابت |
