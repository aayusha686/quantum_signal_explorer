Title:Quantum Signal explorer
Auther: Aayusha Poudel
Problem Statement:How can quantum noise make a signal harder to distinguish?

-Quantum Circuit measurement can vary with noise.To explore this , I use different rotation angles on one qubit to represents three signal strength- weak, medium and strong which conclude each circuit is measured in both ideal simulation and depolarizing noise model which results in computational basis.This is an hypothetical experiment which doesnot process telescope data and detect real gama-ray burst.It only demonstrate the idea of astrophysics.

Method of calculating signal strength : 
Mainly ,there are 3 strength assumed in this project (weak, medium and strong).Firtly in weak signal there shows a roation of 30 degree (=0.5236 rad) concluding the ideal probability of equivalent 6.7% . Likewise for medium and strong signal there showed the rotation of 90 deggree (=1.5708 rad) and 150 degree(=2.618 rad) whose ideal probability of equivalent is 50% and 93.3%.

Result and Findings : 
The noisy model shows change in measurement distribution after adding a noise model.The actual counts depend on simulator execution and depolarization error to match sx gates. 

Key Qiskit Components : 
QuantumCircuit - builds the one-quibit circuit and measurement.
RY gates - encode the selected extract signals and a rotation.
transpile- prepares the circuit for the choosen simulator.
AerSimulator - runs ideal and noisy circuit simulation.
NoiseModel/Depolarizing-error - defines the simulated gate-noise model.
shots = 1000 - repeats measurement to produce counts.

Conclusion : 
Quantum Signal Explorer shows a begineer-level project:encode a simple input , measure it repeatedly,simulate an ideal circuit,introduce noise model and compare outcomes which helps me learn about quantum concept with codes and understating role and limitation of simulation.
 
