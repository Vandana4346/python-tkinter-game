"""
Classic Snake Game built with Python and Tkinter.
Controls: Arrow keys to move, 'R' to restart after Game Over.
"""


import tkinter as tk
import random as rd
import winsound 

# Window and Canvas setup

cellSize = 20
gridCount = 20
windowSize = cellSize * gridCount

score = 0
gameOver = False
food = (-1,-1)

window = tk.Tk()
window.title(f"SNAKE GAME           score = {score}")

canvas = tk.Canvas(window, width = windowSize, height = windowSize, bg = "#7B4DF8")
canvas.pack()

snake = [(3,5),(2,5),(1,5)]
dx, dy = 1,0

def change_dir(event):
    # To change direction

    global dx, dy
    if (event.keysym == 'Up' and dy!=1):
        dx, dy = 0, -1
    elif (event.keysym == 'Down' and dy!=-1):
        dx, dy = 0, 1
    elif (event.keysym == 'Left' and dx!=1):
        dx, dy = -1, 0
    elif (event.keysym == 'Right' and dx!=-1):
        dx, dy = 1, 0

    if(gameOver and event.keysym.lower() == "r"):
        restart()


def spawn_food():
    # To randomly spawn food

    global food
    food = (rd.randint(0, gridCount-1), rd.randint(0, gridCount-1))
    while food in snake:
        food = (rd.randint(0, gridCount), rd.randint(0, gridCount))


def restart():
    # To restart game after Game Over

    global snake, dx, dy, score, gameOver
    snake = [(3,5),(2,5),(1,5)]
    dx, dy = 1,0
    score = 0
    gameOver = False
    window.title(f"SNAKE GAME           score = {score}")
    spawn_food()
    update()

# Main game logic

def update():

    global food
    global score
    global gameOver

    head_col, head_row = snake[0]
    head_col = (head_col + dx) % gridCount
    head_row = (head_row + dy) % gridCount

    if (head_col, head_row) in snake:
        winsound.Beep(200, 300)
        gameOver = True
        canvas.create_text(windowSize // 2, windowSize // 2, text = "   GAME OVER\nPress R to restart", font=("Arial", 18, "bold"), fill="#000000")
        return

    snake.insert(0, (head_col, head_row))
    canvas.delete("all")

    for col, row in snake:
        x1, y1 = col*cellSize, row*cellSize
        canvas.create_rectangle(x1, y1, x1+cellSize, y1+cellSize, fill = "#240677", outline = '#240677')
    window.after(150, update)

    food_col, food_row = food
    x2, y2 = food_col*cellSize, food_row*cellSize
    canvas.create_oval(x2, y2, x2+cellSize, y2+cellSize, fill = '#DBF988', outline = '#DBF988')
    
    if(food == snake[0]):
        winsound.Beep(800, 50)
        snake.insert(0, (head_col, head_row))
        score += 1
        window.title(f"SNAKE GAME           score = {score}")
        spawn_food()

    else:
        snake.pop()



spawn_food()
window.bind("<KeyPress>", change_dir)
update()
window.mainloop()    