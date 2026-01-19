import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import bilinear, lfilter

Fs, signal = wavfile.read("am4k.wav")
signal = signal.astype(np.float32)  

N = len(signal)
freqs = np.fft.fftfreq(N, d=1/Fs)
spectrum = np.abs(np.fft.fft(signal))

plt.figure(figsize=(10, 4))
plt.plot(freqs[:N//2], spectrum[:N//2])
plt.title("Original Signal Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()


f_c = 4000  # Carrier frequency in Hz
t = np.arange(N) / Fs
carrier = 2 * np.cos(2 * np.pi * f_c * t)
demodulated = signal * carrier


demod_spectrum = np.abs(np.fft.fft(demodulated))

plt.figure(figsize=(10, 4))
plt.plot(freqs[:N//2], demod_spectrum[:N//2])
plt.title("Spectrum After Multiplication")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()


f_cut = f_c
w_c = 2 * np.pi * f_cut
Q = np.sqrt(2) / 2  # Approximately 0.707
K = 1


num_s = [K * w_c**2]
den_s = [1, w_c / Q, w_c**2]


num_z, den_z = bilinear(num_s, den_s, Fs)


demodulated_filtered = lfilter(num_z, den_z, demodulated)
demodulated_filtered = lfilter(num_z, den_z, demodulated_filtered) 


demod_final_spectrum = np.abs(np.fft.fft(demodulated_filtered))

plt.figure(figsize=(10, 4))
plt.plot(freqs[:N//2], demod_final_spectrum[:N//2])
plt.title("Final Demodulated Signal Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()


demodulated_filtered = demodulated_filtered / np.max(np.abs(demodulated_filtered))  
wavfile.write("demodulated_output.wav", Fs, demodulated_filtered.astype(np.float32))

print("Demodulated signal saved as 'demodulated_output.wav'")
