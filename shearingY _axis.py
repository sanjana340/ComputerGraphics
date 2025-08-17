import matplotlib.pyplot as plt

points = [(1,1), (0,0), (1,0)]

shy = 2

sheared_points = [(x, y + shy * x) for x, y in points]

x_orig, y_orig = zip(*(points + [points[0]]))
x_shear, y_shear = zip(*(sheared_points + [sheared_points[0]]))

plt.figure(figsize=(6,6))
plt.plot(x_orig, y_orig, 'bo-', label="Original")
plt.plot(x_shear, y_shear, 'ro-', label="Y-Sheared")
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.xlim(-2, 4)  
plt.ylim(-2, 4)
plt.grid(True)
plt.legend()
plt.title("Y-Axis Shearing")
plt.gca().set_aspect('equal')
plt.show()
