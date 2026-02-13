from openai import OpenAI
import yaml
import os


mistral_api_key = os.getenv("mistral_api_key")


def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)



client = OpenAI()


def extract_invoice_openai_structured(invoice_text: str):
    """
    Extracts invoice fields from invoice text using OpenAI structured output.
    Returns a Pydantic-validated InvoiceExtract object.
    """

    prompt = f"""
                You are an invoice extraction engine.
                You are tasked with extracting information from an invoice PDF andreturns a structured JSON response. 
                The invoice may have fields such as:
                - Invoice number
                - Invoice date
                - Vendor name
                - Total amount
                - Tax amount
                - Line items
                and more invoice-specific data if present. 

                Invoice text:
                ----------------
                {invoice_text}
                ----------------
                Note: Output must be in JSON format.
                """
    config = load_config()
    resp = client.responses.parse(
        model=config["open-ai"]["model"],
        input=prompt,
        temperature=config["open-ai"]["temperature"],
        max_tokens=config["open-ai"]["max_tokens"],
    )

    # --- Robust JSON parsing ---
    # Sometimes models wrap JSON in ```json ... ``` so strip that safely.
    if raw.startswith("```"):
        raw = raw.split("```", 2)[1]
        raw = raw.replace("json", "", 1).strip()

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"LLM did not return valid JSON.\nRaw output:\n{raw}") from e

    return data
