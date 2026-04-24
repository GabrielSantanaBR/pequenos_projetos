import json
from pathlib import Path

class Storage:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents = True, exist_ok = True)
        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def load(self) -> list[dict]:
        content = self.file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        return json.loads(content)

    def save(self, data: list[dict]) -> None:
        self.file_path.write_text(
            json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8"
        )