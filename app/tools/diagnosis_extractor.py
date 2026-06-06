from pydantic import BaseModel, Field
from app.config.llm import llm


class DiagnosisOutput(BaseModel):

    principal_diagnosis: str

    secondary_diagnoses: list[str] = Field(default_factory=list)


class DiagnosisExtractor:

    def __init__(self):
        self.extractor = llm.with_structured_output(
            DiagnosisOutput
        )

    def extract(self, document_text):

        prompt = f"""
You are reviewing hospital source documents.

TASK:
Extract diagnoses ONLY if explicitly documented.

RULES:
- Never infer.
- Never guess.
- Never create diagnoses.
- If no diagnosis exists return UNKNOWN.
- Principal diagnosis must be directly stated.
- Secondary diagnoses must be explicitly documented.

Return structured output.

DOCUMENT:

{document_text[:15000]}
"""

        return self.extractor.invoke(prompt)