import matplotlib.pyplot as plt

x_orig = [0, 3, 3, 0, 0]
y_orig = [3, 3, 0, 0, 3]

dx = 1
dy = 1

x_new = [x + dx for x in x_orig]
y_new = [y + dy for y in y_orig]


plt.plot(x_orig, y_orig, 'bo-', label='Original Square')

plt.plot(x_new, y_new, 'ro--', label='Translated Square')

plt.title("Square Translation")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
