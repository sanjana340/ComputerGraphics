import matplotlib.pyplot as plt

def plot_circle_points(xc, yc, x, y, points):
    # Add 8 symmetric points
    points.extend([
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x)
    ])

def bresenham_circle_for_loop(xc, yc, r):
    x = 0
    y = r
    d = 3 - 2 * r
    points = []


    for x in range(0, r + 1):
        if x > y:
            break
        plot_circle_points(xc, yc, x, y, points)

        if d < 0:
            d = d + 4 * x + 6
        else:
            d = d + 4 * (x - y) + 10
            y -= 1

    return points

center_x = 0
center_y = 0
radius = 8

circle_points = bresenham_circle_for_loop(center_x, center_y, radius)
x_vals, y_vals = zip(*circle_points)

plt.figure(figsize=(6, 6))
plt.scatter(x_vals, y_vals, color='green')
plt.title("Bresenham's Circle")
plt.gca().set_aspect('equal')
plt.grid(True)
plt.show()
