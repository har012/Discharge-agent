# Agentic Clinical Discharge Summary Generator

## Overview

This project implements an agent-based AI system that converts unstructured clinical source documents into a structured discharge summary draft.

The system is designed with a strong focus on:

* Safety
* Traceability
* Structured outputs
* Error handling
* Human-in-the-loop review

The generated summary is intended as a **draft for clinician review** and not as a final medical document.

---

## Features

### Document Processing

* Native PDF text extraction using PyMuPDF
* OCR fallback for scanned PDFs using Tesseract
* OCR result caching for faster subsequent runs

### Agent Workflow

The agent performs multiple specialized tasks:

1. Diagnosis Extraction
2. Medication Extraction
3. Medication Reconciliation
4. Pending Result Detection
5. Conflict Detection
6. Structured Summary Generation

### Safety Features

* Structured Pydantic outputs
* Pending result detection
* Conflict detection and escalation
* Missing information returned as `UNKNOWN`
* Tool-level error handling
* Execution trace generation

---

## Architecture

```text
PDF
 ↓
Document Reader
 ├── Native PDF Extraction
 └── OCR Fallback
 ↓
Cache Layer
 ↓
Agent Executor
    ├── Diagnosis Extractor
    ├── Medication Extractor
    ├── Medication Reconciliation
    ├── Pending Result Detector
    ├── Conflict Detector
    └── Summary Generator
 ↓
Outputs
    ├── Structured Summary JSON
    └── Execution Trace JSON
```

---

## Project Structure

```text
discharge-agent/
│
├── app/
│   ├── agent/
│   ├── config/
│   ├── models/
│   ├── tools/
│   └── utils/
│
├── data/
│   └── patient PDFs
│
├── cache/
│
├── outputs/
│
├── traces/
│
├── .env
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install langgraph langchain pymupdf pydantic python-dotenv pandas rapidfuzz pytesseract pillow langchain-google-genai
```

### 2. Install Tesseract OCR

Download and install:

https://github.com/UB-Mannheim/tesseract/wiki

Ensure Tesseract is installed and accessible.

Example Windows path:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

Update the OCR configuration if required.

### 3. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Replace with your own Gemini API key.

---

## Running the Project

Place patient PDFs inside:

```text
data/
```

Example:

```text
data/
├── patient_1.pdf
├── patient_2.pdf
├── patient_3.pdf
```

Run:

```bash
python -m app.main
```

The agent will automatically process all PDFs in the `data` folder.

---

## Generated Outputs

### Summary Files

```text
outputs/
├── patient_1_summary.json
├── patient_2_summary.json
├── patient_3_summary.json
```

### Execution Traces

```text
traces/
├── patient_1.json
├── patient_2.json
├── patient_3.json
```

Each trace records:

* Reasoning step
* Tool used
* Tool output

---

## Assumptions

* Source documents may be scanned or text-based PDFs.
* Missing information is returned as `UNKNOWN`.
* Pending investigations are surfaced for review.
* Conflicts are flagged but never automatically resolved.
* Generated summaries require clinician review before use.

---

## Limitations

* OCR quality impacts extraction quality.
* Medication reconciliation depends on available admission/discharge medication data.
* Some handwritten documents may require manual review.
* Clinical decisions should not be made solely from generated outputs.

---

## Future Improvements

* Retrieval-based document chunking
* Better admission medication extraction
* Confidence scoring
* Human review UI
* Multi-agent planning workflow
* Evaluation metrics and benchmarking

```
```
