"""一覧と検索に共通なデータ型。時間は式のまま保持し、分類は別に付ける。"""
from dataclasses import dataclass, field


@dataclass
class Approach:
    name: str
    time: str
    level: str = "基本"


@dataclass
class Entry:
    id: str
    kind: str
    title: str
    path: str
    summary: str
    approaches: list[Approach]
    source: str = "教材"
    aliases: list[str] = field(default_factory=list)
    related: list[str] = field(default_factory=list)
    primary: int = 0
    review: str = ""
    context: str = ""
    first: str = ""
    trap: str = ""
    space: str = ""
    phases: str = ""
    original: str = ""

    @property
    def main(self):
        return self.approaches[self.primary]


@dataclass
class Operation:
    entry: Entry
    code: str
    output: str
    arguments: str
    result: str
    mutation: str
    stdin: str = ""
    extra: str = ""
