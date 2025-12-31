"""Pytest configuration and shared fixtures."""
import pytest
from unittest.mock import Mock
from project.domain.logger.interfaces import LoggerHandlerInterface


@pytest.fixture
def mock_logger_handler() -> Mock:
    """Create a mock logger handler for testing."""
    return Mock(spec=LoggerHandlerInterface)

