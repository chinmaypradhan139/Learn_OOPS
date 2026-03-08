import numpy as np

# 1. The General Base Class
class QuantumSystem:
    def __init__(self, energy_level):
        self.e0 = energy_level

    def get_hamiltonian(self):
        # Base case: a simple 1x1 matrix (the impurity level)
        return np.array([[self.e0]])

# 2. Generalizing to the Anderson Model (Adding a Metal Bath)
class AndersonModel(QuantumSystem):
    def __init__(self, energy_level, coupling_v):
        super().__init__(energy_level) # Inherit e0
        self.v = coupling_v

    def get_hamiltonian(self):
        # We "Extend" the base behavior by adding the coupling term
        h_base = super().get_hamiltonian()
        # simplified 2x2 representing Impurity + 1 Bath site
        return np.array([[self.e0, self.v],
                         [self.v,  0]])

# 3. Generalizing to Anderson-Holstein (Adding Vibrations/Phonons)
class AndersonHolsteinModel(AndersonModel):
    def __init__(self, energy_level, coupling_v, omega, g):
        super().__init__(energy_level, coupling_v)
        self.omega = omega # Phonon frequency
        self.g = g         # Electron-phonon coupling

    def get_hamiltonian(self):
        # We inherit the Anderson logic and just add the Holstein shift
        h_anderson = super().get_hamiltonian()
        shift = self.g**2 / self.omega
        h_anderson[0,0] -= shift # Apply the polaron shift to the impurity
        return h_anderson

# --- Execution ---
simple_sys = QuantumSystem(energy_level=1.5)
complex_sys = AndersonHolsteinModel(energy_level=1.5, coupling_v=0.5, omega=0.2, g=0.1)

print(f"Base Hamiltonian:\n{simple_sys.get_hamiltonian()}")
print(f"Holstein Hamiltonian:\n{complex_sys.get_hamiltonian()}")
