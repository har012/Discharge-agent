from pydantic import BaseModel, Field


class MedicationReconciliation(BaseModel):

    added: list[str] = Field(
        default_factory=list
    )

    removed: list[str] = Field(
        default_factory=list
    )

    modified: list[str] = Field(
        default_factory=list
    )

    note: str | None = None

    requires_review: bool = False

class MedicationReconciliationTool:

    def reconcile(
        self,
        admission_medications,
        discharge_medications
    ):

        admission = {
            med.name.upper()
            for med in admission_medications
        }

        discharge = {
            med.name.upper()
            for med in discharge_medications
        }

        added = sorted(
            list(discharge - admission)
        )

        removed = sorted(
            list(admission - discharge)
        )

        result = MedicationReconciliation()

        result.added = added
        result.removed = removed

        if not admission_medications:

            result.note = (
                "Admission medication list unavailable"
            )

            result.requires_review = True

        return result