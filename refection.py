import matplotlib.pyplot as plt

A = (3, 4)
B = (6, 4)
C = (5, 6)

Ax = (A[0], -A[1])
Bx = (B[0], -B[1])
Cx = (C[0], -C[1])

Ay = (-A[0], A[1])
By = (-B[0], B[1])
Cy = (-C[0], C[1])

plt.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], 'b-', label="Original Triangle")
plt.scatter(*zip(A, B, C), color='blue')

plt.plot([Ax[0], Bx[0], Cx[0], Ax[0]], [Ax[1], Bx[1], Cx[1], Ax[1]], 'r--', label="Reflection over x-axis")
plt.scatter(*zip(Ax, Bx, Cx), color='red')

plt.plot([Ay[0], By[0], Cy[0], Ay[0]], [Ay[1], By[1], Cy[1], Ay[1]], 'g--', label="Reflection over y-axis")
plt.scatter(*zip(Ay, By, Cy), color='green')

def label_point(point, name, color):
    plt.text(point[0] + 0.2, point[1] + 0.2, f"{name}{point}", color=color)

label_point(A, "A", "blue")
label_point(B, "B", "blue")
label_point(C, "C", "blue")

label_point(Ax, "A'", "red")
label_point(Bx, "B'", "red")
label_point(Cx, "C'", "red") 

label_point(Ay, "A''", "green")
label_point(By, "B''", "green")
label_point(Cy, "C''", "green")

plt.axhline(0, color='black', linewidth=0.8) 
plt.axvline(0, color='black', linewidth=0.8)
plt.grid(True)
plt.axis('equal')
plt.legend()
plt.title("Triangle Reflections over X-axis and Y-axis")
plt.show()

print("Reflection over x-axis:", Ax, Bx, Cx)
print("Reflection over y-axis:", Ay, By, Cy)
