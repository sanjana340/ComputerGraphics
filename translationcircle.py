import matplotlib.pyplot as plt

x1, y1 = 1, 4
radius = 10

x2 = x1 + 5
y2 = y1 + 1

plt.figure()

plt.gca().add_patch(plt.Circle((x1, y1), radius, color='blue', fill=False))
plt.text(x1, y1 + 0.5, f'({x1},{y1})', color='blue', fontsize=10)

plt.gca().add_patch(plt.Circle((x2, y2), radius, color='red', fill=False))
plt.text(x2, y2 + 0.5, f'({x2},{y2})', color='red', fontsize=10)

plt.plot(x1, y1, 'bo') 
plt.plot(x2, y2, 'ro')  

plt.xlim(-10, 20)
plt.ylim(-10, 20)
plt.gca().set_aspect('equal')
plt.grid(True)
plt.show()
