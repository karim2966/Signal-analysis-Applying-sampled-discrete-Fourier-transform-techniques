import numpy as np
import matplotlib.pyplot as plt

fs=1#تردد التقطيع
x=[10.5, 11.2, 10.8, 12.0, 11.5, 12.3, 13.0, 12.8, 13.5, 14.0]
N = len(x)
n=[]
for  i in  range(0,N):
   n.append(i)


plt.figure(figsize=(10, 5))
plt.plot(n, x, marker='o')
plt.title("x(n)")
plt.xlabel("n")
plt.grid(True)
plt.show()

# (Mean)
mean_val = np.mean(x)
print(f"(Mean) = {mean_val}")

#(Variance)
var_val = np.var(x)
print(f"(Variance) = {var_val}")
#(Standard Deviation)
std_val = np.std(x)
print(f"(Standard Deviation) = {std_val}")

#fft
X = []
for k in range(N):
    val = 0
    for n in range(N):
        val += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    X.append(val)

# رسم أطياف الإشارة (المطال – طيف التردد)
f = []
for i in range(0, N):
    f.append(i * fs / N)  
print(f)
plt.figure(figsize=(10, 5))
plt.stem(f, np.abs(X))
plt.title("(Magnitude Spectrum)")
plt.xlabel("(k)HZ")
plt.ylabel("X(k)")
plt.grid(True)
plt.show()




print("\nSummary of Results:")
print("--------------------------------------------------")
print(f"N={N}")
print(f"Fs={fs}")
for i in range(0,N):
    print(f"X[{i}]={X[i]}")
print(f"Mean = {mean_val:.4f}")
print(f"Variance = {var_val:.4f}")
print(f"Standard Deviation = {std_val:.4f}")
print("--------------------------------------------------")
