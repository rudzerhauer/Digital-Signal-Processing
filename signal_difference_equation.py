import numpy as np
import matplotlib.pyplot as plt


n = np.arange(-2, 11)  
N = len(n)


x = np.zeros(N, dtype=float)
x[4] = 1.5  
x[5] = 1.5  
x[6] = 1.5  


b = 0.8
a = 0.7


y = np.zeros(N, dtype=float)


for i in range(N):
   
    y[i] = x[i]
    
    
    if i > 0:
        y[i] += b * x[i-1]
    
    
    if i > 0:
        y[i] += a * y[i-1]
    
  
    if i > 1:
        y[i] += b * a * y[i-2]

# Plotting
plt.figure(figsize=(10, 6))
plt.stem(n, x, linefmt='b-', markerfmt='bo', label='Input x[n]')
plt.stem(n, y, linefmt='r-', markerfmt='ro', label='Output y[n]')
plt.xlabel('n')
plt.ylabel('Amplitude')
plt.title('Input and Output Signals')
plt.grid(True)
plt.legend()
plt.show()

# Print values for verification
print("n:", n)
print("x[n]:", x)
print("y[n]:", y)