import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    if abs(dx)>abs(dy):
        steps=dx
    else:
        steps=dy

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return points

def plot_line(points, title):
    x_values, y_values = zip(*points)
    plt.plot(x_values, y_values, marker='o')
    plt.title(title)
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True)
    plt.show()

x1, y1 = 1, 1
x2, y2 = 4, 3

dda_points = dda_line(x1, y1, x2, y2)
plot_line(dda_points, 'DDA Line Drawing')