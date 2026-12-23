import turtle


def setup_screen():
    screen = turtle.Screen()
    screen.bgcolor("lightblue")
    screen.setup(width=800, height=700)

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    return t


def move_to(t, x, y, heading=None):
    t.penup()
    t.goto(x, y)
    if heading is not None:
        t.setheading(heading)
    t.pendown()


def draw_circle(t, x, y, radius, color):
    move_to(t, x, y)
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


def draw_sun(t):
    t.color("orange")
    t.width(6)
    for i in range(16):
        move_to(t, 300, 250, heading=i * 22.5)
        t.forward(90)
    t.width(1)
    draw_circle(t, 280, 190, 60, "yellow")


def draw_cloud(t, x, y=280):
    coords = [
        (0, 0, 40),
        (-30, 10, 30),
        (30, 10, 30),
        (-50, -10, 25),
        (50, -10, 25),
        (0, -20, 35),
    ]
    for dx, dy, r in coords:
        draw_circle(t, x + dx, y - r, r, "white")


def draw_grass(t):
    t.color("green")
    for i in range(48):
        d = 1 if i % 2 == 0 else -1
        move_to(t, -300 + i * 12.5, -300, heading=75 + (i % 5) * 10)
        t.width(3 - (i % 2))
        n = 70 + (i % 30)
        for _ in range(n // 10):
            t.forward(10)
            t.left(5 * d)
    t.width(1)


def draw_flower(t):
    t.color("darkgreen")
    t.width(4)
    move_to(t, 0, -300, heading=90)
    t.forward(120)
    t.width(1)

    t.color("pink")
    for i in range(8):
        move_to(t, 0, -180, heading=i * 45)
        t.begin_fill()
        t.circle(30, 180)
        t.circle(30, 180)
        t.end_fill()

    draw_circle(t, -20, -200, 30, "yellow")


def draw_heart(t):
    move_to(t, -300, 50, heading=140)
    t.color("red")
    t.begin_fill()
    t.forward(62)
    t.circle(-35, 200)
    t.setheading(60)
    t.circle(-35, 200)
    t.forward(62)
    t.end_fill()


def draw_text(t):
    lines = [
        (0, 45, "purple", "С 8 Марта!", ("Arial", 36, "bold")),
        (0, 25, "deeppink", "Дорогие женщины!", ("Arial", 20, "italic")),
        (0, 5, "blue", "Пусть каждый день будет ярким!", ("Arial", 14, "normal")),
    ]
    for x, y, color, text, font in lines:
        move_to(t, x, y)
        t.color(color)
        t.write(text, align="center", font=font)


def main():
    t = setup_screen()
    draw_sun(t)

    cloud_x = [
        (100, 280),
        (-100, 240),
        (-280, 280),
    ]
    for x, y in cloud_x:
        draw_cloud(t, x, y)

    draw_grass(t)
    draw_flower(t)
    draw_heart(t)
    draw_text(t)
    turtle.done()


if __name__ == "__main__":
    main()