"""Failure classes and exit codes, specified in DES_FAILURE_MAPPING."""
from __future__ import annotations


class StationError(Exception):
    """A failure with an exit code; the message names the cause and next action."""

    exit_code = 1


class UsageError(StationError):
    exit_code = 2


class CredentialsError(StationError):
    exit_code = 3


class NotFoundError(StationError):
    exit_code = 4


class RetrievalError(StationError):
    exit_code = 5
