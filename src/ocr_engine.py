import easyocr
import numpy as np
from typing import List, Dict, Any


class OCRProcessor:
    def __init__(self):
        self.reader = easyocr.Reader(['en'], gpu=False)
    
    def extract(self, image: np.ndarray) -> List[Dict[str, Any]]:
        if image is None or image.size == 0:
            return []
        
        results = self.reader.readtext(image)
        
        if not results:
            return []
        
        extracted_data = []
        for result in results:
            bbox_points, text, confidence = result
            
            if not bbox_points or len(bbox_points) < 4:
                continue
            
            x_coords = [point[0] for point in bbox_points]
            y_coords = [point[1] for point in bbox_points]
            
            x_min = int(min(x_coords))
            y_min = int(min(y_coords))
            x_max = int(max(x_coords))
            y_max = int(max(y_coords))
            
            bbox = (x_min, y_min, x_max, y_max)
            
            extracted_data.append({
                'text': text,
                'bbox': bbox,
                'confidence': float(confidence)
            })
        
        return extracted_data
