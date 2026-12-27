"""
Aegis Platform
Kernel Contract Interface

Every provider inside Aegis implements a Contract.

The Kernel communicates only with contracts,
never with concrete implementations.

Author: Aegis Contributors
License: Apache 2.0
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Contract(ABC):
    """
    Base contract implemented by every platform provider.

    Examples
    --------
    - AI Provider
    - Database Provider
    - Storage Provider
    - Search Provider
    """

    @property
    @abstractmethod
    def id(self) -> str:
        """Unique provider identifier."""
        raise NotImplementedError

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name."""
        raise NotImplementedError

    @property
    @abstractmethod
    def version(self) -> str:
        """Provider version."""
        raise NotImplementedError

    @property
    @abstractmethod
    def capability(self) -> str:
        """Capability implemented by this provider."""
        raise NotImplementedError

    @abstractmethod
    def initialize(self) -> None:
        """
        Initialize the provider.
        """
        raise NotImplementedError

    @abstractmethod
    def shutdown(self) -> None:
        """
        Gracefully stop the provider.
        """
        raise NotImplementedError

    @abstractmethod
    def health(self) -> bool:
        """
        Return provider health status.

        Returns
        -------
        bool
            True if healthy.
        """
        raise NotImplementedError