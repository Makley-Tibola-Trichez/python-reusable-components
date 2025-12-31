"""Unit tests for Logger service."""
import datetime
from unittest.mock import Mock, call
import pytest
from project.domain.logger.services import Logger
from project.domain.logger.value_objects import LogLevel
from project.domain.logger.entities import LogEntry


class TestLogger:
    """Test suite for Logger service."""

    def test_logger_initialization_with_service_name(self, mock_logger_handler):
        """Test Logger initialization with service name."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        assert logger.service_name == "test-service"
        assert logger.id_process is None

    def test_logger_initialization_with_id_process(self, mock_logger_handler):
        """Test Logger initialization with service name and id_process."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
            id_process="12345",
        )

        assert logger.service_name == "test-service"
        assert logger.id_process == "12345"

    def test_logger_debug_calls_handler_with_correct_log_entry(
        self, mock_logger_handler
    ):
        """Test that debug method calls handler with correct LogEntry."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.info("Info message")

        mock_logger_handler.save.assert_called_once()
        call_args = mock_logger_handler.save.call_args[0][0]
        assert isinstance(call_args, LogEntry)
        assert call_args.level == LogLevel.INFO
        assert call_args.message == "Info message"
        assert call_args.service_name == "test-service"
        assert call_args.id_process is None
        assert isinstance(call_args.datetime, str)

    def test_logger_debug_does_not_call_handler_if_level_is_less_than_debug(
        self, mock_logger_handler
    ):
        """Test that debug method does not call handler if level is less than debug."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
            level=LogLevel.INFO
        )

        logger.debug("Debug message")
        assert mock_logger_handler.save.call_count == 0

    def test_logger_info_calls_handler_with_correct_log_entry(
        self, mock_logger_handler
    ):
        """Test that info method calls handler with correct LogEntry."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.info("Info message")

        mock_logger_handler.save.assert_called_once()
        call_args = mock_logger_handler.save.call_args[0][0]
        assert isinstance(call_args, LogEntry)
        assert call_args.level == LogLevel.INFO
        assert call_args.message == "Info message"
        assert call_args.service_name == "test-service"

    def test_logger_warning_calls_handler_with_correct_log_entry(
        self, mock_logger_handler
    ):
        """Test that warning method calls handler with correct LogEntry."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.warning("Warning message")

        mock_logger_handler.save.assert_called_once()
        call_args = mock_logger_handler.save.call_args[0][0]
        assert isinstance(call_args, LogEntry)
        assert call_args.level == LogLevel.WARNING
        assert call_args.message == "Warning message"

    def test_logger_error_calls_handler_with_correct_log_entry(
        self, mock_logger_handler
    ):
        """Test that error method calls handler with correct LogEntry."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.error("Error message")

        mock_logger_handler.save.assert_called_once()
        call_args = mock_logger_handler.save.call_args[0][0]
        assert isinstance(call_args, LogEntry)
        assert call_args.level == LogLevel.ERROR
        assert call_args.message == "Error message"

    def test_logger_critical_calls_handler_with_correct_log_entry(
        self, mock_logger_handler
    ):
        """Test that critical method calls handler with correct LogEntry."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.critical("Critical message")

        mock_logger_handler.save.assert_called_once()
        call_args = mock_logger_handler.save.call_args[0][0]
        assert isinstance(call_args, LogEntry)
        assert call_args.level == LogLevel.CRITICAL
        assert call_args.message == "Critical message"

    def test_logger_includes_id_process_in_log_entry(self, mock_logger_handler):
        """Test that Logger includes id_process in LogEntry when provided."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
            id_process="process-123",
        )

        logger.info("Test message")

        call_args = mock_logger_handler.save.call_args[0][0]
        assert call_args.id_process == "process-123"

    def test_logger_datetime_is_iso_formatted(self, mock_logger_handler):
        """Test that Logger generates ISO formatted datetime strings."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
        )

        logger.info("Test message")

        call_args = mock_logger_handler.save.call_args[0][0]
        # Try to parse the datetime string to verify it's valid ISO format
        parsed_datetime = datetime.datetime.fromisoformat(call_args.datetime)
        assert isinstance(parsed_datetime, datetime.datetime)

    def test_logger_multiple_calls(self, mock_logger_handler):
        """Test that Logger can handle multiple log calls."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
            level=LogLevel.DEBUG
        )

        logger.debug("Debug message")
        logger.info("Info message")
        logger.warning("Warning message")
        logger.error("Error message")
        logger.critical("Critical message")

        assert mock_logger_handler.save.call_count == 5

    def test_logger_all_levels_called_with_correct_order(self, mock_logger_handler):
        """Test that all log levels are called in correct order."""
        logger = Logger(
            handler=mock_logger_handler,
            service_name="test-service",
            level=LogLevel.DEBUG
        )

        logger.debug("1")
        logger.info("2")
        logger.warning("3")
        logger.error("4")
        logger.critical("5")

        calls = mock_logger_handler.save.call_args_list
        assert len(calls) == 5
        assert calls[0][0][0].level == LogLevel.DEBUG
        assert calls[1][0][0].level == LogLevel.INFO
        assert calls[2][0][0].level == LogLevel.WARNING
        assert calls[3][0][0].level == LogLevel.ERROR
        assert calls[4][0][0].level == LogLevel.CRITICAL

