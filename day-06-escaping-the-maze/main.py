from maze import *

while not at_goal():
    if right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()

print("Maze solved!")
screen.exitonclick()









# count = 0
# while count <= 4:
    # tim.forward(100)
    # tim.left(90)
    # count += 1

# tim.forward(100) - Move forward 100 units
# tim.backward(100) - Move backward 100 units
# tim.left(90) - Turn left by 90°
# tim.right(90) - Turn right by 90°
# tim.penup() - Move without drawing
# tim.pendown() -Resume drawing

# move() - move forward 1 step
# turn_right() - Rotate left by 90°
# turn_left() - Rotate left by 90°
# right_is_clear() - Check for a wall on the right
# front_is_clear() - Check for a wall ahead
# at_goal() - Check whether the exit has been reached
# tim.goto(x, y) - Moves the turtle to a specific coordinate
# tim.stamp() - Leaves an imprint of the turtle's current shape
# tim.shape("square") - Changes the turtle's shape to a square

#secret_number = 7
#ask_user = int(input("Guess a number: "))

#while ask_user != secret_number:
    #if ask_user < secret_number:
        #print("Too low")
    #else:
        #print("Too high")
    #print("You guessed it wrong")
    #ask_user = int(input("Guess again: "))

# print("You're right")