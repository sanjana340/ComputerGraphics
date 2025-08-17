import matplotlib.pyplot as plt

def midpoint_line_integer(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    x, y = x1, y1
    points.append((x, y))

    d = 2 * dy - dx         
    d1 = 2 * (dy - dx)  

    for _ in range(dx):
        x += 1
        if d < 0:
            d = d + 2*dy
        else:
            y += 1
            d = d + d1
        points.append((x, y))

    return points
import matplotlib.pyplot as plt

def plot_line(points, title):
    x_val, y_val = zip(*points)
    plt.plot(x_val, y_val, marker='o', color='green')

    # Add value labels
    for x, y in points:
        plt.text(x, y + 0.3, f'({x}, {y})', ha='center', fontsize=9)

    plt.title(title)
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True)
    plt.xticks(range(min(x_val) - 1, max(x_val) + 2))
    plt.yticks(range(min(y_val) - 1, max(y_val) + 2))
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()



x1, y1 =9,18
x2, y2 = 14,22
midpoint_points = midpoint_line_integer(x1, y1, x2, y2)
plot_line(midpoint_points, 'Midpoint Line Drawing')
