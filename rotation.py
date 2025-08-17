import math
import matplotlib.pyplot as plt

angle = 90
radian = math.radians(angle)

cos_a = math.cos(radian)
sin_a = math.sin(radian)

A = (0, 0)
B = (1, 0)
C = (1, 1)

def rotate(x, y):
    x_new = x * cos_a - y * sin_a
    y_new = x * sin_a + y * cos_a
    return (x_new, y_new )

A1 = rotate(*A)
B1 = rotate(*B)
C1 = rotate(*C)

x_orig = [A[0], B[0], C[0], A[0]]
y_orig = [A[1], B[1], C[1], A[1]]
plt.plot(x_orig, y_orig, 'bo-', label="Original")

x_rot = [A1[0], B1[0], C1[0], A1[0]]
y_rot = [A1[1], B1[1], C1[1], A1[1]]
plt.plot(x_rot, y_rot, 'ro--', label="Rotated 90°")

plt.text(A[0]+0.05, A[1], "A", color='blue') 
plt.text(*B, "B", color='blue')
plt.text(*C, "C", color='blue')
plt.text(A1[0]-0.15, A1[1], "A'", color='red')  
plt.text(*B1, "B'", color='red')
plt.text(*C1, "C'", color='red')

plt.axis('equal')
plt.grid(True)
plt.legend()
plt.title("Triangle Rotated 90° Anti-Clockwise")
plt.show()
