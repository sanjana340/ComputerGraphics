import matplotlib.pyplot as plt

def bresenham_line(x1,y1,x2,y2):
    points=[]
    dx=x2-x1
    dy=y2-y1

    x,y=x1,y1

    points.append((x,y))

    p=2*dy-dx
    for _ in range(dx):
        x+=1
        if p<0:
            p= p+2*dy
        
        else:
            p=p+2*dy-2*dx
            y+=1
            points.append((x,y))

    return points
    
def plot_line(points, title):
    x_val,y_val=zip(*points)
    plt.plot(x_val,y_val,marker='o')
    plt.title(title)
    plt.xlabel('X-axix')
    plt.ylabel('Y-axix')
    plt.grid(True)
    plt.show()

        
        
x1,y1=2,3
x2,y2=9,8

bresenham_points=bresenham_line(x1,y1,x2,y2)
plot_line (bresenham_points,'Bresenham line drawing')   


