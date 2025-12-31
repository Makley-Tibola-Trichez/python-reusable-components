from dataclasses import dataclass
from .value_objects import LogLevel


@dataclass
class LogEntry:
    level: LogLevel
    message: str
    datetime: str  # ISO formatted datetime string
    service_name: str
    id_process: str | None
