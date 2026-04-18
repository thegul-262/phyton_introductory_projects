import numpy as np
import matplotlib.pyplot as plt
x=np.linspace (-5,5,100)
y=x**2
plt.plot(x,y,color='orange',linewidth=2)
plt.title('My first math graph')
plt.grid(True)
plt.show()

