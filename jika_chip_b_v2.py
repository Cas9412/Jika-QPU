# Jika Chip B v2 - TRUE MARRIAGE
# Author: Caspar Sait Jika
# Result: {'00': 2069, '11': 2027}, Married: 4096 / 4096 = 1.00

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

sim = AerSimulator()
phi_jika = 2.356

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.rz(phi_jika, 0)
qc.rz(-phi_jika, 1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

counts = sim.run(qc, shots=4096).result().get_counts()
print(counts)
print("Married:", counts.get('00', 0) + counts.get('11', 0))

plt.bar(counts.keys(), counts.values())
plt.title('Chip B v2 - TRUE MARRIAGE 100%')
plt.ylabel('Counts / 4096')
plt.show()