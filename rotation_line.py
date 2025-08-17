import math
import matplotlib.pyplot as plt

A = (0, 0)
B = (4, 4)

angle = 30
radian = math.radians(angle)

cos_a = math.cos(radian)
sin_a = math.sin(radian)

def rotate(x, y):
    x_new = x * cos_a - y * sin_a
    y_new = x * sin_a + y * cos_a
    return round(x_new, 3), round(y_new, 3)

A_rot = rotate(*A)
B_rot = rotate(*B)

plt.plot([A[0], B[0]], [A[1], B[1]], 'bo-', label="Original Line")

plt.plot([A_rot[0], B_rot[0]], [A_rot[1], B_rot[1]], 'ro--', label=f"Rotated {angle}° CCW")

plt.axis('equal')
plt.grid(True)
plt.legend()
plt.title(f"Line Segment Rotated {angle}° Counter-Clockwise")
plt.show()

print("Original Coordinates: A =", A, ", B =", B)
print(f"Rotated Coordinates: A' = {A_rot}, B' = {B_rot}")
