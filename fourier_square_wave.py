import numpy as np
import matplotlib.pyplot as plt

def fourier_coefficients(n, T, tau):
    """
    Compute the Fourier series coefficients for a periodic square wave.
    n: Harmonic index (can be an array)
    T: Period of the signal
    tau: Pulse width (duty cycle duration)
    """
    omega_0 = 2 * np.pi / T  # Fundamental angular frequency
    C_n = (tau / T) * np.sinc(n * tau / T)  # sinc(x) = sin(pi*x) / (pi*x)
    return C_n

# Given parameters
T = 6  # Period (ms)
tau = 2  # Pulse width (ms)
n_values = np.arange(-10, 11)  # Harmonics from -10 to 10

# Compute Fourier coefficients
C_n = fourier_coefficients(n_values, T, tau)

# Plot magnitude spectrum
plt.figure(figsize=(10, 5))
plt.stem(n_values, np.abs(C_n), basefmt=" ")

plt.xlabel("Harmonic Index n")
plt.ylabel("|C_n|")
plt.title("Magnitude Spectrum of the Square Wave")
plt.grid()
plt.show()

