import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0,10,1)
y = 5*x+3
print(x)
print(y)

plt.plot(x,y,'--')
plt.show()
