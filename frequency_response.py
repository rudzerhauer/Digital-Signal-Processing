#y(n)=0.28x(n)+0.72y(n−1)
#y(n)−0.72y(n−1)=0.28x(n)
#Y(z)−0.72(1/z)Y(z)=0.28X(z)
#Y(z)(1−0.72(1/z))=0.28X(z)
#H(z)=0.28/(1−0.72(1/z))
#
#
# ----- first task is up
#
#

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz


b = [0.28]      
a = [1, -0.72]  


print("Frequency Response: H(e^jΩ) = 0.28 / (1 - 0.72 e^-jΩ)")


w, H = freqz(b, a, worN=1024)  
frequencies = w / np.pi       


plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(frequencies, np.abs(H))
plt.xlabel("Normalized Frequency (Ω/π)")
plt.ylabel("Magnitude |H(Ω)|")
plt.title("Magnitude Response")
plt.grid()


plt.subplot(1, 2, 2)
plt.plot(frequencies, np.angle(H))
plt.xlabel("Normalized Frequency (Ω/π)")
plt.ylabel("Phase ∠H(Ω) [radians]")
plt.title("Phase Response")
plt.grid()

plt.tight_layout()
plt.show()


omega = 0.1  

H_omega = np.interp(omega, w, H)  
output_amplitude = np.abs(H_omega)
output_phase = np.angle(H_omega)

print(f"Output Amplitude at Ω = 0.1: {output_amplitude:.4f}")
print(f"Output Phase at Ω = 0.1 rad: {output_phase:.4f}")


T = 2 * np.pi / omega  
n = np.arange(0, int(2.1 * T))  
input_signal = np.cos(omega * n)  
output_signal = output_amplitude * np.cos(omega * n + output_phase)  

plt.figure(figsize=(10, 5))
plt.plot(n, input_signal, label="Input Signal x(n)")
plt.plot(n, output_signal, label="Output Signal y(n)", linestyle='dashed')
plt.xlabel("Sample Index (n)")
plt.ylabel("Amplitude")
plt.title("Input vs. Output Signal (Ω = 0.1 rad/sample)")
plt.legend()
plt.grid()
plt.show()

#bonus
plt.figure(figsize=(6, 6))
plt.polar([0, 0], [0, 1], 'b-', label="Input Phasor (A=1, φ=0)")  # Input
plt.polar([0, output_phase], [0, output_amplitude], 'r--', label="Output Phasor")
plt.title("Initial Phasors of Input and Output Signals")
plt.legend(loc="upper right")
plt.show()