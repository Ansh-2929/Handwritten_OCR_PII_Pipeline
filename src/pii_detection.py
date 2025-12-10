import re
import spacy
from typing import List, Dict, Any


nlp = spacy.load("en_core_web_sm")


def detect_pii(text: str) -> List[Dict[str, Any]]:
    if not text:
        return []
    
    results = []
    
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    for match in re.finditer(email_pattern, text):
        results.append({
            "entity": "EMAIL",
            "value": match.group(),
            "start": match.start(),
            "end": match.end()
        })
    
    phone_pattern = r'\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
    for match in re.finditer(phone_pattern, text):
        results.append({
            "entity": "PHONE",
            "value": match.group(),
            "start": match.start(),
            "end": match.end()
        })
    
    date_pattern = r'\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}[/-]\d{1,2}[/-]\d{1,2}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b'
    for match in re.finditer(date_pattern, text, re.IGNORECASE):
        results.append({
            "entity": "DATE",
            "value": match.group(),
            "start": match.start(),
            "end": match.end()
        })
    
    id_pattern = r'\b(?:MRN|Patient ID|ID|SSN|Social Security)[\s:]*[#]?[\s]*[A-Z0-9-]+\b'
    for match in re.finditer(id_pattern, text, re.IGNORECASE):
        results.append({
            "entity": "ID_NUMBER",
            "value": match.group(),
            "start": match.start(),
            "end": match.end()
        })
    
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ["PERSON", "ORG", "LOC"]:
            entity_type = "PERSON" if ent.label_ == "PERSON" else "ORG" if ent.label_ == "ORG" else "LOCATION"
            results.append({
                "entity": entity_type,
                "value": ent.text,
                "start": ent.start_char,
                "end": ent.end_char
            })
    
    seen = set()
    unique_results = []
    for result in results:
        key = (result["entity"], result["value"], result["start"], result["end"])
        if key not in seen:
            seen.add(key)
            unique_results.append(result)
    
    return unique_results
