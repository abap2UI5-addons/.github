"""One GitHub Actions summary per reconciliation, including partial runs."""
import os


class Report:
    def __init__(self):
        self.target = "unresolved"
        self.matrix = "Waiting for core tags"
        self.states = {}

    def text(self):
        ready = sum(v.startswith("Tagged") for v in self.states.values())
        lines = [f"## abap2UI5 rollout · {self.target}", "", f"Installation matrix — {self.matrix}", ""]
        if self.states:
            lines += [f"**{ready}/{len(self.states)}** add-ons with verified tag targets", "",
                      "| Add-on | This run |", "| --- | --- |"]
            for name, state in self.states.items():
                url = f"https://github.com/abap2UI5-addons/{name}"
                lines.append(f"| [{name}]({url}/actions) | {state} |")
        return "\n".join(lines) + "\n"

    def publish(self):
        path = os.getenv("GITHUB_STEP_SUMMARY")
        if path:
            with open(path, "a", encoding="utf-8") as out:
                out.write(self.text())
        else:
            print(self.text())
