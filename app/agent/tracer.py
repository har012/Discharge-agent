import json
from pathlib import Path


class Tracer:

    def __init__(self):

        self.steps = []

    def add_step(
        self,
        reasoning,
        tool,
        result
    ):

        self.steps.append(
            {
                "reasoning": reasoning,
                "tool": tool,
                "result": result
            }
        )

    def save(self, patient_id):

        Path("traces").mkdir(
            exist_ok=True
        )

        with open(
            f"traces/{patient_id}.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.steps,
                f,
                indent=2
            )