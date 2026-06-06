import re

class PendingDetector:

    KEYWORDS = [
        "awaited",
        "pending",
        "report awaited",
        "follow-up report",
        "culture awaited",
        "culture pending"
    ]

    def detect(self, text):

        findings = set()

        lines = text.split("\n")

        for line in lines:

            lower = line.lower()

            if any(
                k in lower
                for k in self.KEYWORDS
            ):
                findings.add(
                    line.strip()
                )

        return list(findings)