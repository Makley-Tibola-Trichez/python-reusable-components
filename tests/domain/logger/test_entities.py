"""Unit tests for LogEntry entity."""
import pytest
from project.domain.logger.entities import LogEntry
from project.domain.logger.value_objects import LogLevel


class TestLogEntry:
    """Test suite for LogEntry entity."""

    def test_log_entry_creation_with_all_fields(self):
        """Test creating a LogEntry with all fields."""
        log_entry = LogEntry(
            level=LogLevel.INFO,
            message="Test message",
            datetime="2024-01-01T12:00:00",
            service_name="test-service",
            id_process="12345",
        )

        assert log_entry.level == LogLevel.INFO
        assert log_entry.message == "Test message"
        assert log_entry.datetime == "2024-01-01T12:00:00"
        assert log_entry.service_name == "test-service"
        assert log_entry.id_process == "12345"

    def test_log_entry_creation_without_id_process(self):
        """Test creating a LogEntry without id_process."""
        log_entry = LogEntry(
            level=LogLevel.DEBUG,
            message="Debug message",
            datetime="2024-01-01T12:00:00",
            service_name="test-service",
            id_process=None,
        )

        assert log_entry.level == LogLevel.DEBUG
        assert log_entry.message == "Debug message"
        assert log_entry.id_process is None

    def test_log_entry_with_different_levels(self):
        """Test LogEntry creation with different log levels."""
        levels = [
            LogLevel.DEBUG,
            LogLevel.INFO,
            LogLevel.WARNING,
            LogLevel.ERROR,
            LogLevel.CRITICAL,
        ]

        for level in levels:
            log_entry = LogEntry(
                level=level,
                message=f"{level.value} message",
                datetime="2024-01-01T12:00:00",
                service_name="test-service",
                id_process=None,
            )
            assert log_entry.level == level
