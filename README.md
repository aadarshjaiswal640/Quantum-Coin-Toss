# Quantum Coin Toss Simulator

This Python application simulates quantum coin tosses using IBM's Qiskit library. Unlike classical coins that are either heads or tails, quantum coins can exist in a superposition of both states until measured.

## Features

- Simulates quantum coin tosses using qubits in superposition
- Allows simulation of multiple coins (qubits) simultaneously
- Runs multiple experiments (shots) to demonstrate probability distributions
- Visualizes results using histograms
- Shows quantum states using Bloch sphere visualization (for single qubit)
- Provides educational explanations about quantum computing concepts

## Requirements

- Python 3.8+
- Qiskit 2.0+
- Qiskit-Aer
- Matplotlib
- NumPy

## Installation

1. Make sure you have Python 3.8 or later installed
2. Install the required packages:

```bash
pip install qiskit qiskit-aer matplotlib numpy
```

## Running the Simulator

Run the simulator with:

```bash
python quantum_coin_toss.py
```

You'll be prompted to enter:
1. The number of coins (qubits) to simulate - values between 1-5 are recommended
2. The number of tosses/experiments to run - 1000 is a good starting point

The application will then:
- Create and display a quantum circuit with Hadamard gates to put the qubits in superposition
- Run the simulation
- Display results of all tosses and their distribution
- Provide an interpretation of the results
- Show histograms of the outcomes
- For single-qubit simulations, display a Bloch sphere visualization
- Provide educational information about quantum concepts

## Understanding the Results

- For a single coin (qubit), you should see close to a 50-50 distribution between heads (0) and tails (1)
- For multiple coins, you'll see 2^n possible outcomes (where n is the number of coins), all with roughly equal probability
- The circuit diagram shows Hadamard gates (H) applied to each qubit to create superposition

## Quantum Computing Concepts

1. **Superposition**: A quantum bit (qubit) can exist in multiple states simultaneously until measured
2. **Measurement**: Observing a qubit "collapses" it to a classical state (0 or 1)
3. **Quantum Circuit**: A sequence of quantum gates that manipulate qubits
