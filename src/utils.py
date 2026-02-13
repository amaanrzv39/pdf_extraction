import fitz
import os
from mistralai import Mistral
from logs import logger
import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import io
import base64
import yaml


mistral_api_key = os.getenv("mistral_api_key")


def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)


def ocr_service(image_bytes: bytes) -> str:
    """
    Simple OCR using local Tesseract.
    Takes image bytes (PNG/JPG) and returns extracted text.
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    text = pytesseract.image_to_string(img)
    return text.strip()


def extract_text_from_pdf(pdf_file):
    doc = fitz.open(pdf_file)
    pages = []

    for page in doc:
        page_text = ""

        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if block["type"] == 0: # Text block
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        page_text += span.get("text", "") + " "
                page_text += "\n"

            elif block["type"] == 1: # Image block
                bbox = block.get("bbox")
                if not bbox:
                    continue

                rect = fitz.Rect(bbox)
                pix = page.get_pixmap(clip=rect, dpi=250, alpha=False)
                image_bytes = pix.tobytes("png")

                ocr_text = ocr_service(image_bytes)

                if ocr_text:
                    page_text += "\n----- OCR IMAGE/TABLE -----\n"
                    page_text += ocr_text + "\n"

        pages.append(page_text.strip())
    doc.close()
    return "\n".join(pages)


# Advanced image summarization using vision-capable LLM  
def image_summarization(base64_image, config):

    config = load_config()
    client = Mistral(api_key=mistral_api_key)

    prompt = """Analyze the content of the image and extract the text present in it..."""

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": f"data:image/png;base64,{base64_image}"}
            ]
        }
    ]

    chat_response = client.chat.complete(
        model=config["mistral"]["model"],
        messages=messages,
        max_tokens=config["mistral"]["max_tokens"],
        temperature=config["mistral"]["temperature"],
    )

    return chat_response.choices[0].message.content