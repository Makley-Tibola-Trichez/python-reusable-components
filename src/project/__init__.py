from .domain.logger.services import Logger
from .infraestructure.logger.json_logger_handler import JsonLoggerHandler


def main() -> None:
    handler = JsonLoggerHandler()
    logger = Logger(handler, service_name="teste")

    logger.critical("Critical error occurred")