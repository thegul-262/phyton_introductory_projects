import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(-5,5,100)
y=x**2
x0=2
y0=x0**2
m=2*x0
y_teget=m*(x-x0)+y0
plt.plot(x,y)
plt.plot(x,y_teget)
plt.scatter(x0,y0,color='red')
plt.legend()
plt.grid(True)
plt.show()
