import datetime
from .interfaces import LoggerHandlerInterface, LoggerInterface
from .value_objects import LogLevel
from .entities import LogEntry


class Logger(LoggerInterface):
    def __init__(
        self,
        handler: LoggerHandlerInterface,
        service_name: str,
        id_process: str | None = None,
        level: LogLevel = LogLevel.INFO,
    ) -> None:
        super().__init__()
        self.__handler = handler
        self.service_name = service_name
        self.id_process = id_process
        self._level = level

    def _log(self, level: LogLevel, message: str) -> None:
        if level < self._level:
            return
        
        self.__handler.save(
            LogEntry(
                level=level,
                service_name=self.service_name,
                datetime=datetime.datetime.now().isoformat(),
                message=message,
                id_process=self.id_process,
            )
        )

    def debug(self, message: str) -> None:
        self._log(LogLevel.DEBUG, message)

    def info(self, message: str) -> None:
        self._log(LogLevel.INFO, message)

    def warning(self, message: str) -> None:
        self._log(LogLevel.WARNING, message)

    def error(self, message: str) -> None:
        self._log(LogLevel.ERROR, message)

    def critical(self, message: str) -> None:
        self._log(LogLevel.CRITICAL, message)
