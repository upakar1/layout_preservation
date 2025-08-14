from ocr_utils import ocr_preserve_layout

if __name__ == "__main__":
    file_path = "sample_image.jpg"  # Can be JPG, PNG, or PDF
    output_file = "output.txt"

    text_with_layout = ocr_preserve_layout(file_path)

    print("=== OCR Output (Layout Preserved) ===")
    print(text_with_layout)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text_with_layout)

    print(f"\nSaved OCR output to {output_file}")
