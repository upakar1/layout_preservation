import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os

def ocr_preserve_layout(file_path, min_confidence=30):
    """Extract text from image/PDF preserving horizontal alignment more accurately."""

    ext = os.path.splitext(file_path)[1].lower()
    images = convert_from_path(file_path) if ext == ".pdf" else [Image.open(file_path)]
    all_text = []

    for image in images:
        data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DATAFRAME)
        data = data[data.conf > min_confidence]
        data = data.sort_values(by=["block_num", "par_num", "line_num", "left"])

        for _, line_df in data.groupby(["block_num", "par_num", "line_num"]):
            if line_df.empty:
                continue

            words = []
            page_width = image.width
            last_left = 0
            for _, word in line_df.iterrows():
                # Calculate proportional spaces relative to page width
                gap = word['left'] - last_left
                space_count = int(gap / page_width * 110)  # adjust factor as needed
                words.append(" " * space_count + str(word['text']))
                last_left = word['left'] + word['width']
            all_text.append("".join(words))
        all_text.append("\n")

    return "\n".join(all_text)
