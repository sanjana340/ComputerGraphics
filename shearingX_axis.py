import matplotlib.pyplot as plt

original = [(1, 1), (0, 0), (1, 0)]
shx = 2 

sheared = [(x + shx * y, y) for x, y in original]

x_orig, y_orig = zip(*(original + [original[0]]))
x_shear, y_shear = zip(*(sheared + [sheared[0]]))

plt.figure(figsize=(6,6))
plt.plot(x_orig, y_orig, 'go-', label='Original')
plt.plot(x_shear, y_shear, 'ro-', label='X-Sheared')
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.xlim(-1, 4) 
plt.ylim(-1, 3)
plt.grid(True)
plt.legend()
plt.gca().set_aspect('equal')
plt.title("X-Axis Shearing")
plt.show()
