import re
from typing import List, Dict, Any


def clean_text(ocr_results: List[Dict[str, Any]]) -> str:
    if not ocr_results:
        return ""
    
    texts = [result.get('text', '') for result in ocr_results if result.get('text')]
    
    if not texts:
        return ""
    
    combined = ' '.join(texts)
    
    combined = re.sub(r'\s+', ' ', combined)
    
    combined = re.sub(r'([A-Za-z])0([A-Za-z])', r'\1O\2', combined)
    combined = re.sub(r'([A-Za-z])0([A-Za-z])', r'\1O\2', combined)
    
    combined = re.sub(r'([A-Za-z])1([A-Za-z])', r'\1I\2', combined)
    combined = re.sub(r'^1([A-Za-z])', r'I\1', combined)
    combined = re.sub(r'([A-Za-z])1$', r'\1I', combined)
    
    return combined.strip()
