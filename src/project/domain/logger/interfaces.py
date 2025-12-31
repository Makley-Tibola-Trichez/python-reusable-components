from typing import Protocol
from .entities import LogEntry


class LoggerInterface(Protocol):
    def debug(self, message: str) -> None: ...

    def info(self, message: str) -> None: ...

    def warning(self, message: str) -> None: ...

    def error(self, message: str) -> None: ...

    def critical(self, message: str) -> None: ...


class LoggerHandlerInterface(Protocol):
    def save(
        self,
        log_entry: LogEntry,
    ) -> None: ...
