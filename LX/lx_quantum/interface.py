"""
Abstract interface for our Quantum classes.
"""

from abc import ABCMeta, abstractmethod
from contextlib import contextmanager


class Qubit(metaclass=ABCMeta):
    @abstractmethod
    def h(self):
        pass

    @abstractmethod
    def x(self):
        pass

    @abstractmethod
    def measure(self):
        pass

    @abstractmethod
    def get_state(self):
        pass

    @abstractmethod
    def reset(self):
        pass


class QuantumDevice(metaclass=ABCMeta):
    @abstractmethod
    def allocate_qubit(self) -> Qubit:
        pass

    @abstractmethod
    def deallocate_qubit(self, qubit: Qubit) -> Qubit:
        pass

    @contextmanager
    def using_qubit(self):
        qubit = self.allocate_qubit()
        try:
            yield qubit
        finally:
            qubit.reset()
            self.deallocate_qubit(qubit)
