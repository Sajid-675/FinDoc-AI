# FinDoc-AI
# FinDoc AI – Intelligent Invoice Processing & Anomaly Detection

**FinDoc AI** is an AI-powered invoice processing project designed to extract structured information from invoices, validate financial and tax-related details, and eventually identify suspicious or anomalous invoices before payment.

The project combines **PDF text extraction, Large Language Models (LLMs), Python-based validation, and Machine Learning** to build an intelligent invoice verification pipeline.

Currently, the project focuses on extracting invoice information using a locally running LLM through Ollama.

---

## Project Objective

Financial institutions and businesses process large volumes of invoices. Manual verification can be time-consuming and may overlook inconsistencies.

FinDoc AI aims to automate parts of this process by:

- Extracting structured information from invoice documents.
- Identifying missing or inconsistent invoice fields.
- Checking invoice calculations and tax details.
- Detecting duplicate invoices.
- Identifying unusual financial patterns using Machine Learning.
- Flagging potentially suspicious invoices for human review.

**Long-term goal:** Build an intelligent invoice verification and anomaly detection system that can support financial document processing workflows.

---

## System Architecture

```text
                  Invoice PDF
                      |
                      v
             PDF Text Extraction
                  PyMuPDF
                      |
                      v
                Markdown File
                      |
                      v
               Local LLM (Ollama)
                  Qwen3:8B
                      |
                      v
              Structured JSON
                      |
                      v
             Data Cleaning & Parsing
                      |
                      v
             Invoice Validation
                      |
           +----------+----------+
           |          |          |
           v          v          v
        GSTIN      Arithmetic  Duplicate
      Validation  Validation  Detection
           |          |          |
           +----------+----------+
                      |
                      v
             ML Anomaly Detection
                      |
                      v
              Risk Assessment
                      |
                      v
              Human Review
```

---

## Technology Stack

| Technology          | Purpose                         |
| ------------------- | ------------------------------- |
| Python              | Main programming language       |
| PyMuPDF             | PDF text extraction             |
| Ollama              | Running LLMs locally            |
| Qwen3:8B            | Invoice information extraction  |
| Requests            | Communication with Ollama API   |
| JSON                | Structured invoice data         |
| Regular Expressions | Pattern matching and validation |
| Scikit-learn        | Planned anomaly detection       |

---

## Current Implementation

### 1. PDF Text Extraction

**Status: Completed**

- Extract text from PDF invoices using PyMuPDF.
- Convert extracted PDF content into Markdown.
- Preserve tables and invoice information where possible.

### 2. Local LLM Integration

**Status: Completed**

- Integrated Ollama with Python.
- Configured the locally installed Qwen3:8B model.
- Connected to the Ollama chat API.
- Used structured JSON output for invoice extraction.

### 3. Invoice Information Extraction

**Status: Initial Prototype Completed**

The current extraction pipeline identifies:

- Invoice number
- Invoice date
- Delivery/service date
- Due date
- Currency
- Vendor information
- Recipient information
- Tax IDs
- Invoice line items
- Tax rates
- Net, tax and gross amounts
- Payment reference
- Bank and payment details

### 4. Initial Extraction Test

Tested the system using a sample invoice.

Example extracted information:

| Field          | Extracted Value |
| -------------- | --------------- |
| Invoice Number | 32873283232     |
| Invoice Date   | 29/12/2026      |
| Currency       | INR             |
| Net Amount     | ₹200.00         |
| Tax Rate       | 18%             |
| Tax Amount     | ₹36.00          |
| Gross Amount   | ₹236.00         |

The model successfully extracted most of the invoice information.

Some fields still require improvement, particularly vendor/recipient identification, tax ID ownership, and line-item normalization.

---

## Development Progress

| Component                              | Status                    |
| -------------------------------------- | ------------------------- |
| PDF text extraction                    | Completed                 |
| PDF to Markdown conversion             | Completed                 |
| Ollama local integration               | Completed                 |
| Qwen3:8B integration                   | Completed                 |
| Structured JSON extraction             | Initial version completed |
| Extraction accuracy evaluation         | In progress               |
| Data cleaning and normalization        | Planned                   |
| JSON schema validation                 | Planned                   |
| Invoice arithmetic validation          | Planned                   |
| GSTIN validation                       | Planned                   |
| CGST, SGST and IGST consistency checks | Planned                   |
| Duplicate invoice detection            | Planned                   |
| Vendor transaction history             | Planned                   |
| Machine Learning anomaly detection     | Planned                   |
| Risk scoring and human review          | Planned                   |

---

## Project Roadmap

### Phase 1 – Document Processing

- [x] PDF text extraction
- [x] Markdown conversion
- [x] Local LLM integration
- [x] Structured invoice extraction
- [ ] Improve extraction accuracy
- [ ] Support scanned invoices through OCR

### Phase 2 – Data Validation

- [ ] Validate extracted JSON against a schema
- [ ] Normalize dates and numerical values
- [ ] Validate invoice calculations
- [ ] Validate GSTIN format
- [ ] Check tax rates and GST consistency
- [ ] Identify missing or inconsistent information

### Phase 3 – Fraud and Anomaly Detection

- [ ] Detect duplicate invoices
- [ ] Analyze vendor transaction history
- [ ] Identify unusual invoice amounts
- [ ] Detect abnormal tax patterns
- [ ] Develop ML-based anomaly detection models
- [ ] Generate invoice risk scores

### Phase 4 – Application Development

- [ ] Develop backend API
- [ ] Build invoice upload interface
- [ ] Display extracted invoice information
- [ ] Show validation results and anomaly flags
- [ ] Add human review workflow

---

## Running the Project Locally

### Prerequisites

- Python
- Ollama
- Qwen3:8B

### 1. Clone the repository

```bash
git clone https://github.com/Sajid-675/FinDoc-AI.git
cd FinDoc-AI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the Ollama model

```bash
ollama pull qwen3:8b
```

### 4. Start Ollama

Make sure the Ollama service is running.


---

## Important Notes

- The current implementation is an experimental prototype.
- LLM-extracted information must be independently validated.
- GSTIN extraction does not constitute official GST registration verification.
- An anomaly flag does not automatically prove fraud.
- Human review is important for financial decisions.

---

## Developer

**Sajid Ikbal**

IIT Madras – BS in Data Science and Applications

GitHub: [Sajid-675](https://github.com/Sajid-675)

---

*FinDoc AI is an ongoing learning and portfolio project focused on AI-powered financial document processing, invoice validation and anomaly detection.*
