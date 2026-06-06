from pydantic import BaseModel, Field


class DischargeSummary(BaseModel):

    patient_demographics: str | None = None

    admission_date: str | None = None

    discharge_date: str | None = None

    principal_diagnosis: str | None = None

    secondary_diagnoses: list[str] = Field(
        default_factory=list
    )

    hospital_course: str | None = None

    procedures: list[str] = Field(
        default_factory=list
    )

    discharge_medications: list[str] = Field(
        default_factory=list
    )

    allergies: str | None = None

    follow_up_instructions: list[str] = Field(
        default_factory=list
    )

    pending_results: list[str] = Field(
        default_factory=list
    )

    discharge_condition: str | None = None

    clinician_review_flags: list[str] = Field(
        default_factory=list
    )