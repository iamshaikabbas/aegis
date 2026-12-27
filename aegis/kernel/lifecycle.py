"""
Kernel lifecycle manager.
"""

from __future__ import annotations

from enum import Enum


class KernelState(str, Enum):
    CREATED = "created"
    INITIALIZING = "initializing"
    RUNNING = "running"
    STOPPED = "stopped"


class KernelLifecycle:
    def __init__(self) -> None:
        self.state = KernelState.CREATED

    def initialize(self) -> None:
        self.state = KernelState.INITIALIZING

    def start(self) -> None:
        self.state = KernelState.RUNNING

    def stop(self) -> None:
        self.state = KernelState.STOPPED


lifecycle = KernelLifecycle()