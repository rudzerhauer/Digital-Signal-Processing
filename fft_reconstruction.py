import numpy as np
import matplotlib.pyplot as plt

x = np.zeros(10)
x[1] = 1
x[2] = 3
x[3] = 1

X = np.fft.fft(x)


x_reconstructed = np.fft.ifft(X)


plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.stem(range(10), x)
plt.title("Original signal x(n)")
plt.xlabel("n")
plt.ylabel("Amplitude")

plt.subplot(1, 2, 2)
plt.stem(range(10), x_reconstructed.real)
plt.title("Reconstruted signal (IDFT)")
plt.xlabel("n")
plt.ylabel("Amplitude")

plt.tight_layout()
plt.show()
