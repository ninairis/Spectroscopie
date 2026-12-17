import numpy as np
import matplotlib.pyplot as plt
# from scipy.optimize import curve_fit

d = 1e-6

theta = [
    7,
    8,
    8.5,
    8.7,
    9,
    9.8,
    10.1,
    11.8,
    15.6,
    17,
    17.6,
    18.2,
    20,
    21,
    24,
    26,
    26.4,
    28.2,
    30.3,
]  ## graden

alpha = np.ones(len(theta)) * 15  ## graden

m = np.arange(1, len(theta) + 1)  ## orde van de diffractie

i = alpha - theta
u = alpha + theta


def lampda(i, u, m):
    return (d * (np.sin(np.radians(i)) - np.sin(np.radians(u)))) / m


lmabda = []

for k in range(len(theta)):
    lmabda.append(lampda(i[k], u[k], m[k]))

## plotten van de golflengtes
plt.plot(theta, lmabda, "o")
plt.xlabel("Theta (graden)")
plt.ylabel("Golflengte (m)")
plt.title("Golflengte vs. Theta")
plt.savefig("golflengte_vs_theta.png")
