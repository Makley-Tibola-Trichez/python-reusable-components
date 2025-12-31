"""Unit tests for JsonLoggerHandler."""
import json
import os
import tempfile
from pathlib import Path
import pytest
from project.infraestructure.logger.json_logger_handler import JsonLoggerHandler
from project.domain.logger.entities import LogEntry
from project.domain.logger.value_objects import LogLevel


class TestJsonLoggerHandler:
    """Test suite for JsonLoggerHandler."""

    def test_json_logger_handler_save_creates_file(self):
        """Test that save method creates a log file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            # Mock the file path by changing directory
            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                handler.save(
                    LogEntry(
                        level=LogLevel.INFO,
                        message="Test message",
                        datetime="2024-01-01T12:00:00",
                        service_name="test-service",
                        id_process=None,
                    )
                )
            finally:
                os.chdir(original_cwd)

            assert log_file.exists()

    def test_json_logger_handler_save_writes_correct_json(self):
        """Test that save method writes correct JSON format."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                log_entry = LogEntry(
                    level=LogLevel.INFO,
                    message="Test message",
                    datetime="2024-01-01T12:00:00",
                    service_name="test-service",
                    id_process="12345",
                )

                handler.save(log_entry)
            finally:
                os.chdir(original_cwd)

            with open(log_file, "r") as f:
                content = f.read().strip()
                data = json.loads(content)

            assert data["level"] == LogLevel.INFO.value
            assert data["message"] == "Test message"
            assert data["datetime"] == "2024-01-01T12:00:00"
            assert data["service_name"] == "test-service"
            assert data["id_process"] == "12345"

    def test_json_logger_handler_save_appends_to_file(self):
        """Test that save method appends to existing file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                log_entry1 = LogEntry(
                    level=LogLevel.INFO,
                    message="First message",
                    datetime="2024-01-01T12:00:00",
                    service_name="test-service",
                    id_process=None,
                )

                log_entry2 = LogEntry(
                    level=LogLevel.ERROR,
                    message="Second message",
                    datetime="2024-01-01T12:01:00",
                    service_name="test-service",
                    id_process=None,
                )

                handler.save(log_entry1)
                handler.save(log_entry2)
            finally:
                os.chdir(original_cwd)

            with open(log_file, "r") as f:
                lines = f.readlines()

            assert len(lines) == 2
            data1 = json.loads(lines[0].strip())
            data2 = json.loads(lines[1].strip())

            assert data1["message"] == "First message"
            assert data1["level"] == LogLevel.INFO.value
            assert data2["message"] == "Second message"
            assert data2["level"] == LogLevel.ERROR.value

    def test_json_logger_handler_save_with_all_log_levels(self):
        """Test that save method works with all log levels."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                levels = [
                    LogLevel.DEBUG,
                    LogLevel.INFO,
                    LogLevel.WARNING,
                    LogLevel.ERROR,
                    LogLevel.CRITICAL,
                ]

                for level in levels:
                    handler.save(
                        LogEntry(
                            level=level,
                            message=f"{level.value} message",
                            datetime="2024-01-01T12:00:00",
                            service_name="test-service",
                            id_process=None,
                        )
                    )
            finally:
                os.chdir(original_cwd)

            with open(log_file, "r") as f:
                lines = f.readlines()

            assert len(lines) == 5
            for i, level in enumerate(levels):
                data = json.loads(lines[i].strip())
                assert data["level"] == level.value

    def test_json_logger_handler_save_with_none_id_process(self):
        """Test that save method handles None id_process correctly."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                handler.save(
                    LogEntry(
                        level=LogLevel.INFO,
                        message="Test message",
                        datetime="2024-01-01T12:00:00",
                        service_name="test-service",
                        id_process=None,
                    )
                )
            finally:
                os.chdir(original_cwd)

            with open(log_file, "r") as f:
                data = json.loads(f.read().strip())

            assert data["id_process"] is None

    def test_json_logger_handler_save_creates_newline_after_each_entry(self):
        """Test that save method adds newline after each JSON entry."""
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "logs.json"
            handler = JsonLoggerHandler()

            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                handler.save(
                    LogEntry(
                        level=LogLevel.INFO,
                        message="Test message",
                        datetime="2024-01-01T12:00:00",
                        service_name="test-service",
                        id_process=None,
                    )
                )
            finally:
                os.chdir(original_cwd)

            with open(log_file, "r") as f:
                content = f.read()

            # Should end with newline
            assert content.endswith("\n")
            # Should be valid JSON when stripped
            json.loads(content.strip())

