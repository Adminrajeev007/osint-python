from dataclasses import dataclass, field


@dataclass
class DorkResult:
    title: str
    url: str
    snippet: str = ""


@dataclass
class QueryBundle:
    topic: str
    queries: list[str] = field(default_factory=list)
