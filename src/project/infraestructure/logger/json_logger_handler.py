from dataclasses import asdict
from ...domain.logger.interfaces import LogEntry, LoggerHandlerInterface


class JsonLoggerHandler(LoggerHandlerInterface):
    def save(self, log_entry: LogEntry) -> None:
        import json

        with open("logs.json", "a") as f:
            json.dump(asdict(log_entry), f)
            f.write("\n")
