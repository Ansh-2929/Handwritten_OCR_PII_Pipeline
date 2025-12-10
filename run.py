import os
import argparse
import glob
from src.pipeline import process_document


def print_pii_summary(filename: str, pii_list: list):
    print(f"\n{'='*60}")
    print(f"File: {filename}")
    print(f"{'='*60}")
    
    if not pii_list:
        print("No PII detected.")
        return
    
    print(f"Detected {len(pii_list)} PII entities:")
    print("-" * 60)
    
    pii_by_type = {}
    for pii in pii_list:
        entity_type = pii.get("entity", "UNKNOWN")
        if entity_type not in pii_by_type:
            pii_by_type[entity_type] = []
        pii_by_type[entity_type].append(pii.get("value", ""))
    
    for entity_type, values in sorted(pii_by_type.items()):
        print(f"\n{entity_type}:")
        for value in values:
            print(f"  - {value}")
    
    print(f"\n{'='*60}\n")


def process_single_file(filepath: str):
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        return
    
    try:
        print(f"Processing: {filepath}")
        result = process_document(filepath)
        
        filename = os.path.basename(filepath)
        print_pii_summary(filename, result["pii_found"])
        
        print(f"✓ Text saved to: {os.path.join('output', f'{os.path.splitext(filename)[0]}_text.txt')}")
        print(f"✓ PII saved to: {os.path.join('output', f'{os.path.splitext(filename)[0]}_pii.json')}")
        print(f"✓ Redacted image saved to: {result['redacted_image']}")
        
    except Exception as e:
        print(f"Error processing {filepath}: {str(e)}")


def process_all_files():
    input_dir = "data/input"
    
    if not os.path.exists(input_dir):
        print(f"Error: Input directory not found: {input_dir}")
        return
    
    image_extensions = ["*.jpg", "*.jpeg", "*.png", "*.bmp", "*.tiff", "*.tif"]
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(glob.glob(os.path.join(input_dir, ext)))
        image_files.extend(glob.glob(os.path.join(input_dir, ext.upper())))
    
    if not image_files:
        print(f"No image files found in {input_dir}")
        return
    
    print(f"Found {len(image_files)} image file(s) to process...\n")
    
    for filepath in sorted(image_files):
        process_single_file(filepath)


def main():
    parser = argparse.ArgumentParser(
        description="Handwritten OCR PII Pipeline - Process images for OCR and PII detection"
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--file",
        type=str,
        help="Process a single image file (e.g., --file test.jpg)"
    )
    group.add_argument(
        "--all",
        action="store_true",
        help="Process all images in data/input/ directory"
    )
    
    args = parser.parse_args()
    
    if args.file:
        if os.path.isabs(args.file):
            filepath = args.file
        else:
            filepath = os.path.join("data", "input", args.file)
        process_single_file(filepath)
    elif args.all:
        process_all_files()


if __name__ == "__main__":
    main()
