from dataclasses import dataclass, field

from app.models.schemas import (
    Conflict,
    Escalation,
    AgentTrace,
    MedicationChange,
    DischargeSummary
)


@dataclass
class AgentState:

    patient_id: str

    documents: dict = field(default_factory=dict)

    diagnoses: list = field(default_factory=list)

    admission_medications: list = field(default_factory=list)

    discharge_medications: list = field(default_factory=list)

    medication_changes: list[MedicationChange] = field(default_factory=list)

    conflicts: list[Conflict] = field(default_factory=list)

    pending_results: list = field(default_factory=list)

    escalations: list[Escalation] = field(default_factory=list)

    summary: DischargeSummary | None = None

    trace: list[AgentTrace] = field(default_factory=list)

    iteration_count: int = 0

    completed: bool = False