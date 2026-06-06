from pathlib import Path

from app.tools.document_reader import (
    DocumentReader
)

from app.agent.executor import (
    AgentExecutor
)

reader = DocumentReader()
agent = AgentExecutor()

for pdf in Path("data").glob("*.pdf"):

    patient_id = pdf.stem

    print(f"\nProcessing {patient_id}")

    text = reader.extract_text(
        str(pdf)
    )

    result = agent.execute(
        text,
        patient_id=patient_id
    )

    print(
        f"Completed {patient_id}"
    )