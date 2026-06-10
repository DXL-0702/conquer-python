from typing import Protocol


class Exporter(Protocol):
    def export(self, rows: list[dict[str, object]]) -> str:
        ...


class CsvExporter:
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return ""
        headers = list(rows[0].keys())
        lines = [",".join(headers)]
        for row in rows:
            lines.append(",".join(str(row[header]) for header in headers))
        return "\n".join(lines)


class MarkdownExporter:
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return ""
        headers = list(rows[0].keys())
        title = "| " + " | ".join(headers) + " |"
        divider = "| " + " | ".join("---" for _ in headers) + " |"
        body = ["| " + " | ".join(str(row[header]) for header in headers) + " |" for row in rows]
        return "\n".join([title, divider, *body])


def render_report(exporter: Exporter, rows: list[dict[str, object]]) -> str:
    return exporter.export(rows)


if __name__ == "__main__":
    data = [{"name": "Alice", "score": 92}, {"name": "Bob", "score": 86}]
    print(render_report(CsvExporter(), data))
    print()
    print(render_report(MarkdownExporter(), data))
