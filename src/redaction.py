import cv2
import numpy as np
import os
from typing import List, Dict, Any


def redact_image(original_img: np.ndarray, ocr_results: List[Dict[str, Any]], 
                 pii_list: List[Dict[str, Any]], original_path: str = None) -> str:
    if original_img is None:
        raise ValueError("Original image cannot be None")
    
    redacted_img = original_img.copy()
    
    pii_values = [pii["value"].lower() for pii in pii_list]
    
    for ocr_result in ocr_results:
        ocr_text = ocr_result.get("text", "")
        if not ocr_text:
            continue
        
        ocr_text_lower = ocr_text.lower()
        
        for pii_value in pii_values:
            if pii_value in ocr_text_lower or ocr_text_lower in pii_value:
                bbox = ocr_result.get("bbox")
                if bbox and len(bbox) == 4:
                    x_min, y_min, x_max, y_max = bbox
                    cv2.rectangle(redacted_img, (x_min, y_min), (x_max, y_max), (0, 0, 0), -1)
                break
    
    if original_path:
        base, ext = os.path.splitext(original_path)
        output_path = f"{base}_redacted.jpg"
    else:
        output_path = "redacted_output_redacted.jpg"
    
    cv2.imwrite(output_path, redacted_img)
    
    return output_path
