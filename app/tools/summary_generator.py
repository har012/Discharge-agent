from app.config.llm import llm

from app.models.discharge_summary import (
    DischargeSummary
)


class SummaryGenerator:

    def __init__(self):

        self.generator = (
            llm.with_structured_output(
                DischargeSummary
            )
        )

    def generate(
        self,
        document_text,
        diagnoses,
        medications,
        reconciliation,
        pending_results,
        conflicts
    ):

        prompt = f"""
You are generating a discharge summary draft.

IMPORTANT:

This is a DRAFT for clinician review.

Never invent information.

If a field is missing,
return UNKNOWN.

Use only the supplied facts.

Diagnoses:

{diagnoses}

Medications:

{medications}

Medication Reconciliation:

{reconciliation}

Pending Results:

{pending_results}

Conflicts:

{conflicts}

Hospital Documents:

{document_text[:12000]}

Generate:

- Patient demographics
- Admission date
- Discharge date
- Principal diagnosis
- Secondary diagnoses
- Hospital course
- Procedures
- Discharge medications
- Allergies
- Follow-up instructions
- Pending results
- Discharge condition
- Clinician review flags
"""

        return self.generator.invoke(
            prompt
        )