import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0,3)
x=float(input("Enter a number"))
y=x**2
left_boundry=0
right_boundry=3
x_area=np.linspace(left_boundry,right_boundry,100)
y_area=x_area**2
if x>3:
    print("not defined boundry")
else:
    print("area of this space:",y_area)
    plt.fill_between(x_area,y_area,color='peachpuff',alpha=0.5)
    plt.title("my integral")
    plt.grid(True)
    plt.show()