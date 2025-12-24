"""
Quantum Coin Toss Simulator

This program simulates quantum coin tosses using IBM's Qiskit library.
Unlike classical coins that are either heads or tails, quantum coins exist
in a superposition of both states until measured.
"""

import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit.quantum_info import Statevector

def create_quantum_coin_circuit(num_coins=1):
    """
    Create a quantum circuit that simulates one or more coin tosses.
    
    Args:
        num_coins (int): Number of quantum coins (qubits) to simulate.
        
    Returns:
        QuantumCircuit: The quantum circuit representing the coin toss experiment.
    """
    # Create a quantum circuit with specified number of qubits (coins)
    # and same number of classical bits to store measurement results
    circuit = QuantumCircuit(num_coins, num_coins)
    
    # Apply Hadamard gate to each qubit to create superposition
    # This is like spinning the coin - it's neither heads nor tails until observed
    for coin in range(num_coins):
        circuit.h(coin)
        
    # Measure all qubits (observe the coins)
    for coin in range(num_coins):
        circuit.measure(coin, coin)
        
    return circuit

def simulate_quantum_coin_toss(circuit, shots=1000):
    """
    Simulate the quantum circuit representing coin tosses.
    
    Args:
        circuit (QuantumCircuit): The quantum circuit to simulate.
        shots (int): Number of times to run the experiment.
        
    Returns:
        dict: Results of the simulation, with binary strings as keys and counts as values.
    """
    # Use Qiskit's AerSimulator
    simulator = AerSimulator()
    
    # Transpile the circuit for the simulator
    transpiled_circuit = transpile(circuit, simulator)
    
    # Run the circuit simulation
    result = simulator.run(transpiled_circuit, shots=shots).result()
    
    # Get the counts from the result
    counts = result.get_counts()
    
    return counts

def visualize_superposition_state(num_coins=1):
    """
    Visualize the quantum state in superposition before measurement.
    
    Args:
        num_coins (int): Number of quantum coins (qubits) to visualize.
        
    Returns:
        matplotlib.figure.Figure: Figure object containing the Bloch sphere visualization.
    """
    # Create a circuit without measurement to show superposition
    circuit = QuantumCircuit(num_coins)
    
    # Apply Hadamard gate to each qubit
    for coin in range(num_coins):
        circuit.h(coin)
    
    # Get the statevector
    statevector = Statevector.from_instruction(circuit)
    
    # Plot the quantum state
    if num_coins == 1:
        # For a single qubit, we can show the Bloch sphere
        fig = plot_bloch_multivector(statevector)
        return fig
    else:
        # For multiple qubits, we can just return the statevector data
        return statevector

def interpret_results(counts, num_coins):
    """
    Interpret the results of the quantum coin toss experiment.
    
    Args:
        counts (dict): Results from the quantum simulation.
        num_coins (int): Number of quantum coins used.
        
    Returns:
        str: Interpretation of the results.
    """
    total_shots = sum(counts.values())
    interpretation = "\nInterpretation of Results:\n"
    interpretation += "=" * 30 + "\n"
    
    if num_coins == 1:
        # For a single coin
        heads_count = counts.get('0', 0)
        tails_count = counts.get('1', 0)
        heads_percentage = (heads_count / total_shots) * 100
        tails_percentage = (tails_count / total_shots) * 100
        
        interpretation += f"Heads ('0'): {heads_count} times ({heads_percentage:.2f}%)\n"
        interpretation += f"Tails ('1'): {tails_count} times ({tails_percentage:.2f}%)\n"
        interpretation += "\nIn an ideal quantum system, we expect a 50-50 distribution between heads and tails.\n"
        interpretation += "Any deviation is due to the probabilistic nature of quantum mechanics and simulator limitations.\n"
    else:
        # For multiple coins
        interpretation += f"With {num_coins} coins, we have {2**num_coins} possible outcomes.\n"
        interpretation += "Each outcome should appear with roughly equal probability (~1/{0}).\n".format(2**num_coins)
        
        # Sort outcomes by count for clearer presentation
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        for outcome, count in sorted_counts[:5]:  # Show top 5 outcomes
            binary = outcome
            # Convert binary string to human-readable coin states
            coin_states = []
            for bit in binary:
                if bit == '0':
                    coin_states.append("H")  # Heads
                else:
                    coin_states.append("T")  # Tails
            
            percentage = (count / total_shots) * 100
            interpretation += f"Outcome {''.join(coin_states)} (binary {binary}): {count} times ({percentage:.2f}%)\n"
        
        if len(sorted_counts) > 5:
            interpretation += "... and other outcomes\n"
    
    return interpretation

def main():
    """Main function to run the quantum coin toss simulator."""
    print("\n=== Quantum Coin Toss Simulator using Qiskit ===\n")
    print("This program simulates coin tosses using quantum computing principles.")
    print("In quantum mechanics, coins can exist in a superposition of both heads and tails")
    print("until they are 'measured' (observed).\n")
    
    # Get user input for number of coins
    while True:
        try:
            num_coins = int(input("Enter the number of coins (1-5 recommended): "))
            if num_coins <= 0:
                print("Number of coins must be positive.")
                continue
            if num_coins > 10:
                confirm = input(f"Using {num_coins} coins will generate {2**num_coins} possible outcomes. This may be difficult to visualize. Continue? (y/n): ")
                if confirm.lower() != 'y':
                    continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    # Get user input for number of tosses (shots)
    while True:
        try:
            shots = int(input("Enter the number of tosses/experiments (1000 recommended): "))
            if shots <= 0:
                print("Number of tosses must be positive.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    # Create the quantum circuit
    circuit = create_quantum_coin_circuit(num_coins)
    
    # Print the circuit
    print("\nQuantum Circuit Representation:")
    print(circuit)
    
    # Simulate the quantum coin toss
    print("\nSimulating quantum coin tosses...")
    counts = simulate_quantum_coin_toss(circuit, shots)
    
    # Visualize and explain the results
    print("\nResults:")
    for outcome, count in counts.items():
        print(f"Outcome {outcome}: {count} times")
    
    # Display additional interpretation
    print(interpret_results(counts, num_coins))
    
    # Plot histogram of results
    plt.figure(figsize=(10, 6))
    plot_histogram(counts)
    plt.title(f"Results of {shots} Quantum Coin Tosses with {num_coins} Coin(s)")
    plt.ylabel("Counts")
    plt.xlabel("Outcome (0=Heads, 1=Tails)")
    
    # Show superposition visualization for educational purposes
    print("\nVisualizing the quantum state before measurement (superposition)...")
    if num_coins == 1:
        # For one qubit, show Bloch sphere
        bloch_fig = visualize_superposition_state(num_coins)
        plt.figure(figsize=(10, 6))
        plt.title("Quantum State in Superposition (Bloch Sphere)")
        plt.axis('off')
        
    # Add educational information
    print("\n=== Quantum Computing Concepts ===")
    print("\nSuperposition:")
    print("In classical computing, a bit can be either 0 or 1.")
    print("In quantum computing, a qubit can exist in a superposition of both 0 and 1 states")
    print("until it's measured. This is represented by the Hadamard gate (H) in our circuit.")
    
    print("\nMeasurement:")
    print("When we measure a qubit in superposition, it 'collapses' to either 0 or 1")
    print("with probabilities determined by its quantum state. This is why we get")
    print("a distribution of results when we run the experiment multiple times.")
    
    print("\nThe histogram shows the distribution of outcomes across all experiments.")
    print("In a perfect quantum system with enough trials, we expect approximately")
    print("equal probabilities for all possible outcomes.\n")
    
    # Show plots
    plt.show()

if __name__ == "__main__":
    main()
