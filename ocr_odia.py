import pytesseract
from pdf2image import convert_from_path
import os

# Update Tesseract installation path if required
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_odia_text_from_pdf(pdf_path):
    """
    Extracts Odia and English text from a PDF using Tesseract OCR
    and saves the result into a text file inside an 'output' folder.
    """

    if not os.path.exists(pdf_path):
        print("PDF file not found. Check the file path.")
        return

    print("Converting PDF pages to images...")
    pages = convert_from_path(pdf_path, 300, poppler_path=r"D:\poppler-25.07.0\Library\bin")

    print("Extracting text using OCR...")
    extracted_text = ""

    for i, page in enumerate(pages):
        text = pytesseract.image_to_string(page, lang="ori+eng")
        extracted_text += f"\n\n--- Page {i + 1} ---\n{text.strip()}"

    output_folder = os.path.join(os.path.dirname(pdf_path), "output")
    os.makedirs(output_folder, exist_ok=True)

    pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
    output_file_path = os.path.join(output_folder, f"{pdf_name}_text_output.txt")

    with open(output_file_path, "w", encoding="utf-8") as f:
        f.write(extracted_text.strip())

    print(f"Extraction complete. Output saved to: {output_file_path}")


# Example usage
pdf_file_path = r"D:\office project\OCR_Odia\Science RESPIRATION.pdf"
extract_odia_text_from_pdf(pdf_file_path)
