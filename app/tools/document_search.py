class DocumentSearch:

    def search(self, text: str, keywords: list[str]):

        lines = text.split("\n")

        matches = []

        for i, line in enumerate(lines):

            lower = line.lower()

            if any(k.lower() in lower for k in keywords):

                start = max(0, i - 10)
                end = min(len(lines), i + 20)

                matches.append(
                    "\n".join(lines[start:end])
                )

        return "\n\n".join(matches)