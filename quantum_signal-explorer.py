# pip install qiskit qiskit-aer 
# python quantum_signal_explorer.py

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

print("Quantum Signal Explorer")
print("1. Weak signal")
print("2. Medium signal")
print("3. Strong signal")

choice = input("Choose signal (1/2/3): ")

if choice == "1":
    angle = 0.5236
    signal_name = "Weak"
    degrees = 30

elif choice == "2":
    angle = 1.5708
    signal_name = "Medium"
    degrees = 90

elif choice == "3":
    angle = 2.618
    signal_name = "Strong"
    degrees = 150

else:
    print("Invalid choice!")
    raise SystemExit

circuit = QuantumCircuit(1, 1)

circuit.ry(angle, 0)
circuit.measure(0, 0)

print("\nQuantum Circuit:")
print(circuit)

shots = 1000

ideal_simulator = AerSimulator()

ideal_circuit = transpile(circuit, ideal_simulator)

ideal_result = ideal_simulator.run(
    ideal_circuit, shots=shots
).result()

ideal_counts = ideal_result.get_counts()

noise_model = NoiseModel()
noise = depolarizing_error(0.05, 1)

noise_model.add_all_qubit_quantum_error(
    noise, ["sx"]
)

noisy_simulator = AerSimulator(noise_model=noise_model)

noisy_circuit = transpile(circuit, noisy_simulator)

noisy_result = noisy_simulator.run(
    noisy_circuit, shots=shots
).result()

noisy_counts = noisy_result.get_counts()

print("\n Results: ")
print("Signal:", signal_name)
print("Signal angle:", degrees, "degrees")

print("\nIdeal Results:")
print(ideal_counts)

print("\nNoisy Results:")
print(noisy_counts)

print("\nExperiment completed!")