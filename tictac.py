import tkinter as tk
from tkinter import ttk

turn = "X"
wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def greeting_player():
    user = username.get().strip()
    if user:
        greet.config(text=f"HELLO, {user}!!")
    else:
        greet.config(text="HELLO, MR RANDOM")

def gamePage():
    user = username.get().strip() or "MR RANDOM"
    player.config(text=f"PLAYER: {user}")
    Home.pack_forget()
    game.pack(expand=True, fill="both")

def move(box):
    global turn
    if box["text"]:
        return
    color = "red" if turn == "X" else "blue"
    box.config(text=turn, fg=color, disabledforeground=color)

    for a, b, c in wins:
        if boxes[a]["text"] == boxes[b]["text"] == boxes[c]["text"] == turn:
            Turn.config(text=f"{turn} wins!")
            for i in (a, b, c):
                boxes[i].config(bg="lightgreen")
            for x in boxes:
                x.config(state="disabled")
            return

    if all(x["text"] for x in boxes):
        Turn.config(text="It's a draw!")
        return

    turn = "O" if turn == "X" else "X"
    Turn.config(text=f"{turn}'s turn")

def Mpage():
    restart_game()
    game.pack_forget()
    Home.pack(expand=True, fill="both")

def restart_game():
    global turn
    turn = "X"
    Turn.config(text="X's turn")
    for box in boxes:
        box.config(text="", state="normal", bg="lightyellow")

window = tk.Tk()
window.title("SIMPLE TIC TAC TOE")
window.geometry("500x500")
window.config(bg="khaki")
style = ttk.Style()
style.configure("TFrame", background="khaki")
style.configure("TLabel", background="khaki")
about = ttk.Label(
    window,
    text="HELLO! THIS IS A SIMPLE GUI PROGRAM TO PLAY TIC TAC TOE GAME",
    wraplength=260
)
about.pack(pady=10)

Home = ttk.Frame(window)
Home.pack(expand=True, fill="both")

askname = ttk.Label(Home, text="ENTER YOUR NAME:")
askname.pack()

username = ttk.Entry(Home, width=30)
username.pack(pady=5)

gBTN = ttk.Button(Home, text="CLICK ME ", command=greeting_player)
gBTN.pack(pady=10)

greet = ttk.Label(Home, text="", font=("Arial", 11, "bold"))
greet.pack(pady=5)

play = ttk.Label(Home, text=" PLAY TIC TAC TOE WITH YOUR FRIEND ")
play.pack(pady=(15, 5))

Pbtn = ttk.Button(Home, text="LET'S PLAY", command=gamePage)
Pbtn.pack(pady=5)

game = ttk.Frame(window)

player = ttk.Label(game, text="", font=("Arial", 12, "bold"))
player.pack(pady=(5, 5))

Turn = ttk.Label(game, text="X's turn")
Turn.pack()

board = tk.Frame(game, bg="black")
board.pack(pady=5)

boxes = []
for row in range(3):
    for col in range(3):
        box = tk.Button(board, text="", width=6, height=2, font=("Arial", 16, "bold"),
                        bg="lightyellow", activebackground="khaki")
        box.grid(row=row, column=col, padx=3, pady=3)
        box.config(command=lambda b=box: move(b))
        boxes.append(box)

restart = ttk.Button(game, text="RESTART", command=restart_game)
restart.pack(pady=5)

back = ttk.Button(game, text="HOME PAGE", command=Mpage)
back.pack(pady=5)

window.mainloop()