from pydantic import BaseModel
from pydantic import Field

from app.config.llm import llm


class Conflict(BaseModel):

    conflict_type: str

    description: str

    sources: list[str] = Field(
        default_factory=list
    )

    requires_review: bool = True


class ConflictOutput(BaseModel):

    conflicts: list[Conflict] = Field(
        default_factory=list
    )


class ConflictDetector:

    def __init__(self):

        self.extractor = (
            llm.with_structured_output(
                ConflictOutput
            )
        )

    def detect(self, document_text):

        prompt = f"""
            You are a clinical safety reviewer.

            TASK:

            Identify ONLY direct contradictions.

            A contradiction means:

            - Two different diagnoses are documented.
            - Two different medication instructions are documented.
            - Two different allergy statuses are documented.
            - Two different discharge conditions are documented.

            DO NOT report:

            - Missing information.
            - Pending results.
            - Illegible text.
            - Unconfirmed assumptions.
            - Lack of evidence.
            - Follow-up recommendations.
            - Missing reports.

            IMPORTANT:

            A missing report is NOT a conflict.

            A pending result is NOT a conflict.

            An illegible section is NOT a conflict.

            A diagnosis appearing in one note but absent from another note is NOT automatically a conflict.

            Only report contradictions where two sources explicitly disagree.

            For every conflict:

            - Quote the exact conflicting statements.
            - Mention the document sections where they were found.
            - Do not interpret beyond what is written.

            Do NOT resolve conflicts.

            Do NOT choose a winner.

            If no conflicts exist, return an empty list.

            DOCUMENT:
            {document_text[:15000]}
            """

        try:

            return self.extractor.invoke(
                prompt
            )

        except Exception as e:

            print(
                f"[CONFLICT DETECTOR ERROR] {e}"
            )

            return ConflictOutput(
                conflicts=[]
            )