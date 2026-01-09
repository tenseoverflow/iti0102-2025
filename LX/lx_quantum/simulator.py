"""Quantum simulator."""

import numpy as np
from interface import QuantumDevice, Qubit

# |0> or KET_0 vector implementation in numpy
KET_0 = np.array([[1], [0]], dtype=complex)

# Hadamard transformation matrix implementation in numpy.
# in order to have our probabilities add up to one, the elements
# of the matrix have to be divided by the square root of two
# ...
# XOR transformation matrix implementation in numpy.
# ...


class SimulatedQubit(Qubit):
    """Our simulated qubit class."""

    def __init__(self):
        """
        SimulatedQubit initializer.

        We reset our qubit to make sure it always starts in the KET_0 state.
        """
        self.reset()

    def h(self):
        """
        Hadamard transformation method.

        Applies the Hadamard transformation on our qubit's state.
        """
        pass

    def x(self):
        """
        X transformation method.

        Applies the X transformation on our qubit's state.
        """

    def measure(self) -> bool:
        """
        Measurement method.

        Here you should define a probability of measuring some result.
        Generating a random number and checking if it is within our
        probability limits would be a good way of approximating an
        actual qubit measurement.

        :return: boolean value of our measurement result
        """
        pass

    def reset(self):
        """Reset our qubit to ensure it starts in the correct state."""
        pass

    def get_state(self):
        """Return qubit's state."""
        pass

    def set_state(self, state):
        """Set qubit's state."""
        pass


class SingleQubitSimulator(QuantumDevice):
    """Qubit simulator class for a single Qubit."""

    def __init__(self):
        """Initialize SingleQubitSimulator."""
        self.available_qubits = [SimulatedQubit()]

    def allocate_qubit(self) -> SimulatedQubit:
        """Allocate qubits from list if any are available."""
        pass

    def deallocate_qubit(self, qubit: SimulatedQubit):
        """
        Deallocate qubit.

        Deallocated qubits should go back to available_qubits list.
        """
        pass
