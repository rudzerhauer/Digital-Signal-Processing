import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import lfilter


b = [1, 0.6, 2, 0.6, 1]    
a = [1, -0.92]             


impulse = np.zeros(15)
impulse[0] = 1


h = lfilter(b, a, impulse)


plt.stem(range(15), h)

plt.xlabel("Sample Index (n)")
plt.ylabel("Impulse Response h[n]")
plt.title("Unit Impulse Response of the System")
plt.grid()
plt.show()
