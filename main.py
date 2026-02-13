from fastapi import FastAPI
from src.utils import extract_text_from_pdf
from src.coreai import extract_invoice_openai_structured

app = FastAPI()

@app.post("/extract-invoice")
async def extract_invoice(file: bytes):
    # Step 1: Extract text from PDF
    invoice_text = extract_text_from_pdf(file)

    # Step 2: Use LLM to extract structured data from the invoice text
    extracted_data = extract_invoice_openai_structured(invoice_text)

    return {"extracted_invoices": extracted_data}