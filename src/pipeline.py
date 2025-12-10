import os
import json
from typing import Dict, Any
from src.preprocessing import preprocess_image
from src.ocr_engine import OCRProcessor
from src.text_cleaner import clean_text
from src.pii_detection import detect_pii
from src.redaction import redact_image


_ocr_processor = None


def _get_ocr_processor():
    global _ocr_processor
    if _ocr_processor is None:
        _ocr_processor = OCRProcessor()
    return _ocr_processor


def process_document(image_path: str) -> Dict[str, Any]:
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found: {image_path}")
    
    os.makedirs("output", exist_ok=True)
    
    _, deskewed_original = preprocess_image(image_path)
    
    ocr_processor = _get_ocr_processor()
    ocr_results = ocr_processor.extract(deskewed_original)
    
    cleaned_text = clean_text(ocr_results)
    
    pii_list = detect_pii(cleaned_text)
    
    filename_base = os.path.splitext(os.path.basename(image_path))[0]
    
    text_output_path = os.path.join("output", f"{filename_base}_text.txt")
    with open(text_output_path, "w", encoding="utf-8") as f:
        f.write(cleaned_text)
    
    pii_output_path = os.path.join("output", f"{filename_base}_pii.json")
    with open(pii_output_path, "w", encoding="utf-8") as f:
        json.dump(pii_list, f, indent=2, ensure_ascii=False)
    
    redacted_path = redact_image(deskewed_original, ocr_results, pii_list, 
                                 os.path.join("output", f"{filename_base}.jpg"))
    
    return {
        "ocr_text": cleaned_text,
        "pii_found": pii_list,
        "redacted_image": redacted_path
    }
