import numpy as np
import math
import matplotlib.pyplot as plt

energy_1=0
energy_2=1e-21
energy_3=3e-21
#Energy levels 

k_B = 1.381e-23 #boltzmann constant (J/K)
T = np.linspace(10, 5000, 50) #Kelvin

n=np.array([energy_1,energy_2,energy_3])

bf_1=(np.exp(-energy_1/(k_B*T)))
bf_2=(np.exp(-energy_2/(k_B*T)))
bf_3=(np.exp(-energy_3/(k_B*T)))
#Boltmann Factor e^[-E/(k_B*T)]

q=np.sum(bf_1+bf_2+bf_3) #q=partition quotient
plt.xlabel('Temperature (K)')
plt.ylabel('Boltzmann Factor')
plt.plot(T, bf_1 / q)
plt.plot(T, bf_2/ q)
plt.plot(T, bf_3 / q)
plt.show()
