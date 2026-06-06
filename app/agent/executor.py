from app.agent.tracer import Tracer

from app.tools.diagnosis_extractor import (
    DiagnosisExtractor
)

from app.tools.medication_extractor import (
    MedicationExtractor
)

from app.tools.pending_detector import (
    PendingDetector
)

from app.tools.conflict_detector import (
    ConflictDetector
)

from app.tools.summary_generator import (
    SummaryGenerator
)

from app.tools.medication_reconciliation import (
    MedicationReconciliationTool
)

import json
from pathlib import Path


class AgentExecutor:

    def __init__(self):

        self.tracer = Tracer()

        self.diagnosis_tool = (
            DiagnosisExtractor()
        )

        self.medication_tool = (
            MedicationExtractor()
        )

        self.pending_tool = (
            PendingDetector()
        )

        self.conflict_tool = (
            ConflictDetector()
        )

        self.reconciliation_tool = (
            MedicationReconciliationTool()
        )

        self.summary_tool = (
            SummaryGenerator()
        )

    def execute(self, document_text, patient_id="patient_2"):

        try:
            diagnoses = self.diagnosis_tool.extract(
                document_text
            )

            self.tracer.add_step(
                reasoning="Need diagnoses for discharge summary",
                tool="DiagnosisExtractor",
                result=str(diagnoses)
            )

        except Exception as e:
            diagnoses = None

            self.tracer.add_step(
                reasoning="Diagnosis extraction failed",
                tool="DiagnosisExtractor",
                result=str(e)
            )

        try:
            medications = self.medication_tool.extract(
                document_text
            )

            self.tracer.add_step(
                reasoning="Need medication information",
                tool="MedicationExtractor",
                result=str(medications)
            )

        except Exception as e:

            medications = None

            self.tracer.add_step(
                reasoning="Medication extraction failed",
                tool="MedicationExtractor",
                result=str(e)
            )

        try:
            if medications:

                reconciliation = (
                    self.reconciliation_tool.reconcile(
                        medications.admission_medications,
                        medications.discharge_medications
                    )
                )

            else:

                reconciliation = None

            self.tracer.add_step(
                reasoning="Perform medication reconciliation",
                tool="MedicationReconciliation",
                result=str(reconciliation)
            )

        except Exception as e:

            reconciliation = None

            self.tracer.add_step(
                reasoning="Medication reconciliation failed",
                tool="MedicationReconciliation",
                result=str(e)
            )

        try:
            pending = self.pending_tool.detect(
                document_text
            )

            self.tracer.add_step(
                reasoning="Need pending results",
                tool="PendingDetector",
                result=str(pending)
            )

        except Exception as e:

            pending = None

            self.tracer.add_step(
                reasoning="Pending result detection failed",
                tool="PendingDetector",
                result=str(e)
            )
        
        try:
            conflicts = self.conflict_tool.detect(
                document_text
            )

            self.tracer.add_step(
                reasoning="Need conflict analysis",
                tool="ConflictDetector",
                result=str(conflicts)
            )

        except Exception as e:

            conflicts = None

            self.tracer.add_step(
                reasoning="Conflict detection failed",
                tool="ConflictDetector",
                result=str(e)
            )

        try:
            summary = self.summary_tool.generate(
                document_text,
                diagnoses,
                medications,
                reconciliation,
                pending,
                conflicts
            )

            self.tracer.add_step(
                reasoning="Generate discharge summary",
                tool="SummaryGenerator",
                result="Summary generated successfully"
            )

        except Exception as e:

            summary = None

            self.tracer.add_step(
                reasoning="Summary generation failed",
                tool="SummaryGenerator",
                result=str(e)
            )

        self.tracer.save(
            patient_id
        )

        Path("outputs").mkdir(
            exist_ok=True
        )

        if summary:
            with open(
                f"outputs/{patient_id}_summary.json",
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    summary.model_dump(),
                    f,
                    indent=2
                )
        else:
            print(
                "[WARNING] Summary generation failed."
            )

        return {
            "diagnoses": diagnoses,
            "medications": medications,
            "reconciliation": reconciliation,
            "pending": pending,
            "conflicts": conflicts,
            "summary": summary
        }