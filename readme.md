# Task 1

Workflow of the system:
This system has 2 main components:
- **PDF text extraction** 
- **LLM structured extraction**

PDF text extraction service uses pymupdf library to identify text or image blocks in pdf.

1. Text blocks are simply appended in extracted list.
2. For Image blocks there are two services that can be used to extract info:
    - pytesseract
    - multimodal llm to summarize table/image info.

Final text input from pdf extraction sercive is passed to LLM to extract information related to invoice in well structred json response. The responses can be tuned via few shot learning.

---

## Task 2: Project Structure
```
pdf_extractor/
├── src/   # main folder containing core application logic
    ├── coreai.py # implements extract_invoice_openai_structured function using LLM
    ├── utils.py # contains text extraction functions using pymupdf
├── tests/ # this folder maintains all the unit tests for application
main.py # Fast API app that exposes the service as endpoint
logs.py # Initializes logger to be used in project
config.yaml # store config for LLM, DB etc.
dockerfile # Containerize the code for production
makefile # Contains predefined CLI commands to run/build/deploy this service
requirements.txt # All the required libraries with pinned down version
```