from pydantic import BaseModel, Field

from app.config.llm import llm


class Medication(BaseModel):
    name: str
    dosage: str | None = None
    frequency: str | None = None


class MedicationOutput(BaseModel):

    admission_medications: list[Medication] = Field(
        default_factory=list
    )

    discharge_medications: list[Medication] = Field(
        default_factory=list
    )


class MedicationExtractor:

    def __init__(self):

        self.extractor = llm.with_structured_output(
            MedicationOutput
        )

    def extract(self, document_text):

        prompt = f"""
Review the hospital records.

TASK:

Extract:

1. Admission medications
2. Discharge medications

RULES:

- Only extract medications explicitly documented.
- Never guess.
- If a section is missing return empty list.
- Preserve dosage and frequency when available.

DOCUMENT:

{document_text[:20000]}
"""

        return self.extractor.invoke(prompt)