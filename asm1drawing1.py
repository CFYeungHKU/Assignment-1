import turtle

def draw_rocket():
    t = turtle
    t.reset()
    t.speed(7)
    t.bgcolor("skyblue")
    # Center rocket body
    t.penup()
    t.goto(20, -80)
    t.setheading(90)
    t.pendown()
    t.color("gray")
    t.begin_fill()
    t.forward(120)
    t.circle(20, 180)  # top half-circle
    t.forward(120)
    t.circle(20, 180)  # bottom half-circle
    t.end_fill()
    # Nose cone
    t.penup()
    t.goto(-20, 60)
    t.setheading(60)
    t.pendown()
    t.color("red")
    t.begin_fill()
    t.goto(0, 110)
    t.goto(20, 60)
    t.goto(-20, 60)
    t.end_fill()
    # Windows
    t.penup()
    t.goto(0, 10)
    t.setheading(0)
    t.pendown()
    t.color("lightblue")
    t.begin_fill()
    t.circle(12)
    t.end_fill()
    t.penup()
    t.goto(0, 40)
    t.pendown()
    t.begin_fill()
    t.circle(8)
    t.end_fill()
    # Left fin
    t.penup()
    t.goto(-20, -80)
    t.setheading(-120)
    t.pendown()
    t.color("orange")
    t.begin_fill()
    t.goto(-50, -110)
    t.goto(-20, -110)
    t.goto(-20, -80)
    t.end_fill()
    # Right fin
    t.penup()
    t.goto(20, -80)
    t.setheading(-60)
    t.pendown()
    t.begin_fill()
    t.goto(50, -110)
    t.goto(20, -110)
    t.goto(20, -80)
    t.end_fill()
    # Flame
    t.penup()
    t.goto(-12, -110)
    t.pendown()
    t.color("yellow")
    t.begin_fill()
    t.goto(0, -140)
    t.goto(12, -110)
    t.goto(-12, -110)
    t.end_fill()
    t.hideturtle()
    t.done()

def draw_bus():
    t = turtle
    t.reset()
    t.speed(7)
    t.bgcolor("lightgreen")
    # Draw main body nicely centered
    t.penup()
    t.goto(-100, -40)
    t.pendown()
    t.color("gold")
    t.begin_fill()
    for _ in range(2):
        t.forward(200)
        t.left(90)
        t.forward(80)
        t.left(90)
    t.end_fill()
    # Draw windows
    t.penup()
    t.goto(-85, 10)
    t.pendown()
    t.color("white")
    for i in range(4):
        t.begin_fill()
        for _ in range(2):
            t.forward(35)
            t.left(90)
            t.forward(28)
            t.left(90)
        t.end_fill()
        t.penup()
        t.forward(45)
        t.pendown()
    # Draw door
    t.penup()
    t.goto(65, -40)
    t.setheading(90)
    t.pendown()
    t.color("lightblue")
    t.begin_fill()
    t.forward(50)
    t.right(90)
    t.forward(25)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.forward(25)
    t.end_fill()
    # Wheels
    t.penup()
    t.goto(-70, -70)
    t.pendown()
    t.color("black")
    t.begin_fill()
    t.circle(-15)
    t.end_fill()
    t.penup()
    t.goto(70, -70)
    t.pendown()
    t.begin_fill()
    t.circle(-15)
    t.end_fill()
    t.hideturtle()
    t.done()

print("----- Welcome to the drawing system ----")
while True:
    selection = input("---- Please select what you want to draw:\n"
                      " (1 for rocket, 2 for bus)\n"
                      "Your selection is: ")
    try:
        selection = int(selection)
        if selection == 1:
            draw_rocket()
        elif selection == 2:
            draw_bus()
        else:
            print("Please input the value in [1,2]")
    except Exception:
        print("Please input the value in [1,2]")
