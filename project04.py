import numpy as np
import matplotlib.pyplot as plt
import math
a=int(input("Enter x component"))
b=int(input("Enter y component"))
v=a,b
def magnitude_vector(v=(a,b)):
    return math.sqrt(a**2+b**2)

print(magnitude_vector(v))
plt.quiver(a,b)
plt.quiver(0,0,a,b,angles="xy",color ="red")
plt.grid(True)
plt.show()
