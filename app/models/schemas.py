from pydantic import BaseModel, Field
from typing import List, Optional


class MedicationChange(BaseModel):
    medication: str
    change_type: str  # added, removed, modified
    admission_value: Optional[str] = None
    discharge_value: Optional[str] = None
    reason_documented: bool = False


class Conflict(BaseModel):
    conflict_type: str
    description: str
    sources: list[str] = Field(
        default_factory=list
    )
    requires_review: bool = True


class Escalation(BaseModel):
    severity: str
    reason: str
    requires_clinician_review: bool = True


class AgentTrace(BaseModel):
    step: int
    reasoning: str
    tool_used: str
    result: str


class DischargeSummary(BaseModel):
    patient_demographics: Optional[str] = None

    admission_date: Optional[str] = None
    discharge_date: Optional[str] = None

    principal_diagnosis: Optional[str] = None
    secondary_diagnoses: List[str] = Field(default_factory=list)

    hospital_course: Optional[str] = None

    procedures: List[str] = Field(default_factory=list)

    discharge_medications: List[str] = Field(default_factory=list)

    medication_changes: List[MedicationChange] = Field(default_factory=list)

    allergies: Optional[str] = None

    follow_up_instructions: List[str] = Field(default_factory=list)

    pending_results: List[str] = Field(default_factory=list)

    discharge_condition: Optional[str] = None

    clinician_review_flags: List[str] = Field(default_factory=list)


class Medication(BaseModel):
    name: str
    dosage: str | None = None
    frequency: str | None = None