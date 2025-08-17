import matplotlib.pyplot as plt

x_orig = [0, 3, 3, 0, 0]
y_orig = [3, 3, 0, 0, 3]

scale_x = 2
scale_y = 3

x_scaled = [x * scale_x for x in x_orig]
y_scaled = [y * scale_y for y in y_orig]

plt.plot(x_orig, y_orig, 'bo-', label='Original Square')   
plt.plot(x_scaled, y_scaled, 'ro-', label='Scaled Square') 

plt.title('Original and Scaled Square')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True)
plt.axis('equal')
plt.legend()

plt.show()
