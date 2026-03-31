import pypdf
import io

def extract_text_from_pdf(file_content: bytes) -> str:
    """
    Extracts plain text from a PDF file.
    """
    try:
        pdf_file = io.BytesIO(file_content)
        reader = pypdf.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"PDF Extraction Error: {e}")
        return ""
