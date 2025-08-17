import matplotlib.pyplot as plt

def plot_circle_points(xc, yc, x, y, points):
    # 8-way symmetry
    points.extend([
        (xc + x, yc + y), (xc - x, yc + y),
        (xc + x, yc - y), (xc - x, yc - y),
        (xc + y, yc + x), (xc - y, yc + x),
        (xc + y, yc - x), (xc - y, yc - x)
    ])

def midpoint_circle(xc, yc, r):
    x, y = 0, r
    p = 1 - r
    points = []

    while x <= y:
        plot_circle_points(xc, yc, x, y, points)

        if p < 0:
            x += 1
            p += 2 * x + 1
        else:
            x += 1
            y -= 1
            p += 2 * x - 2 * y + 1

    return points

# Center and radius
cx, cy = 4, 4
r = 10

# Generate points
pts = midpoint_circle(cx, cy, r)
x_vals, y_vals = zip(*pts)

# Plotting
plt.figure(figsize=(6,6))
plt.scatter(x_vals, y_vals, color='skyblue', s=20, label='Circle Points')
plt.scatter(cx, cy, color='black', s=50, label='Center')
plt.text(cx + 0.3, cy + 0.3, f"({cx},{cy})", color="black")

plt.title(f"Midpoint Circle Drawing (Center=({cx},{cy}), Radius={r})")
plt.grid(True, linestyle='--', alpha=0.5)
plt.gca().set_aspect('equal')
plt.legend()
plt.show()
