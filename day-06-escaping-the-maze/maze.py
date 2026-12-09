import turtle

maze = [
    "#########",
    "#S#     #",
    "# # ### #",
    "# #   # #",
    "# ### # #",
    "#     #G#",
    "#########"
]

tim = turtle.Turtle()
tim.speed(0)
tim.shape("square")
tim.penup()

for row in range(len(maze)):
    for column in range(len(maze[row])):
        if maze[row][column] == "#":
            tim.color("cyan")
            tim.goto(column * 20, row * -20)
            tim.stamp()
        elif maze[row][column] == "S":
            tim.color("green")
            tim.goto(column * 20, row * -20)
            tim.stamp()
        elif maze[row][column] == "G":
            tim.color("yellow")
            tim.goto(column * 20, row * -20)
            tim.stamp()

tim.hideturtle()

player = turtle.Turtle()
player.shape("turtle")
player.color("black")
player.penup()
player.goto(20, -20)
player.setheading(270)

def move():
    player.forward(20)

def turn_left():
    player.left(90)

def turn_right():
    player.right(90)

def front_is_clear():
    column = round(player.xcor() / 20)
    row = round(player.ycor() / -20)

    direction = player.heading()

    if direction == 0:
        column += 1
    elif direction == 90:
        row -= 1
    elif direction == 180:
        column -= 1
    elif direction == 270:
        row += 1

    return maze[row][column] != "#"

def right_is_clear():
    column = round(player.xcor() / 20)
    row = round(player.ycor() / -20)

    direction = player.heading()

    if direction == 0:
        row += 1
    elif direction == 90:
        column += 1
    elif direction == 180:
        row -= 1
    elif direction == 270:
        column -= 1

    return maze[row][column] != "#"

def at_goal():
    column = round(player.xcor() / 20)
    row = round(player.ycor() / -20)

    return maze[row][column] == "G"

screen = turtle.Screen()

# for x in range(0, 80, 20):
    # tim.goto(x, x)
    # tim.stamp()