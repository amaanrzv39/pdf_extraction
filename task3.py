from typing import List


def is_pdf(file_bytes: bytes) -> bool:
    """
    Check whether the given bytes represent a PDF file.

    A PDF file starts with the ASCII header: %PDF-

    Args:
        file_bytes: Raw bytes of a file.

    Returns:
        True if the bytes start with a PDF header, otherwise False.
    """
    if not file_bytes:
        return False
    if file_bytes.startswith(b"%PDF-"):
        return True
    return False



def create_prompt(template: str, invoice_fields_list: List[str]) -> str:
    """
    Format an LLM prompt by injecting invoice fields into a template.

    The template must contain the placeholder: {invoice_fields}

    Invoice fields are formatted as bullet points:
    - field1
    - field2
    ...

    Args:
        template: Prompt template containing {invoice_fields}.
        invoice_fields_list: List of invoice fields to extract.

    Returns:
        A formatted prompt string.

    Raises:
        ValueError: If template does not contain {invoice_fields}.
    """
    
    if "{invoice_fields}" not in template:
        raise ValueError("Template must contain the placeholder: {invoice_fields}")

    fields = []
    for field in invoice_fields_list:
        if not isinstance(field, str):
            continue
        field = field.strip()
        if field:

            fields.append(field)

    invoice_fields = "\n" + "\n".join(f"- {f}" for f in fields)
    return template.format(invoice_fields=invoice_fields)
