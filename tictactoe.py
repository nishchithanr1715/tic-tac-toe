import tkinter as tk
from tkinter import messagebox
import math

# -----------------------------
# Check winner function
# -----------------------------
def check_winner(board):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a], (a,b,c)
    if "" not in board:
        return "Draw", ()
    return None, ()

# -----------------------------
# Minimax Algorithm with Alpha-Beta pruning
# -----------------------------
def minimax(board, depth, is_maximizing, alpha=-math.inf, beta=math.inf):
    result, _ = check_winner(board)
    if result == ai:
        return 1
    elif result == human:
        return -1
    elif result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = ai
                score = minimax(board, depth+1, False, alpha, beta)
                board[i] = ""
                best_score = max(score, best_score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = human
                score = minimax(board, depth+1, True, alpha, beta)
                board[i] = ""
                best_score = min(score, best_score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
        return best_score

# -----------------------------
# Find best move for AI
# -----------------------------
def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == "":
            board[i] = ai
            score = minimax(board, 0, False)
            board[i] = ""
            if score > best_score:
                best_score = score
                move = i
    return move

# -----------------------------
# Handle button click (Human move)
# -----------------------------
def on_click(i):
    global current_player
    if board[i] == "" and current_player == human and game_started:
        board[i] = human
        buttons[i].config(text=human, state="disabled", disabledforeground="blue")
        winner, combo = check_winner(board)
        if winner:
            end_game(winner, combo)
            return
        current_player = ai
        root.after(500, ai_turn)

# -----------------------------
# AI Turn
# -----------------------------
def ai_turn():
    global current_player
    move = best_move()
    if move is not None:
        board[move] = ai
        buttons[move].config(text=ai, state="disabled", disabledforeground="red")
    winner, combo = check_winner(board)
    if winner:
        end_game(winner, combo)
        return
    current_player = human

# -----------------------------
# End the game
# -----------------------------
def end_game(winner, combo=()):
    if winner in ("X", "O"):
        for i in combo:
            buttons[i].config(bg="lightgreen")
        msg = f"{winner} Wins!"
    else:
        msg = "It's a Draw!"

    if messagebox.askyesno("Game Over", msg + "\nDo you want to play again?"):
        reset_game()
    else:
        root.quit()

# -----------------------------
# Reset board
# -----------------------------
def reset_game():
    global board, current_player, game_started
    board = [""] * 9
    current_player = "X"
    game_started = False
    for btn in buttons:
        btn.config(text="", state="normal", bg="SystemButtonFace")
    choice_var.set("")  # reset radio selection

# -----------------------------
# Handle player choice from GUI
# -----------------------------
def set_choice():
    global human, ai, current_player, game_started
    choice = choice_var.get()
    if choice == "":
        return
    if choice == "X":
        human, ai = "X", "O"
        current_player = "X"
    else:
        human, ai = "O", "X"
        current_player = "X"
        root.after(500, ai_turn)  # AI starts if player chose O
    game_started = True

# -----------------------------
# Main Tkinter window
# -----------------------------
root = tk.Tk()
root.title("Tic-Tac-Toe (AI)")

board = [""] * 9
current_player = "X"
human, ai = "X", "O"
buttons = []
game_started = False

# Frame for playing board with light blue background
board_frame = tk.Frame(root, bg="lightblue", padx=5, pady=5)
board_frame.grid(row=0, column=0, columnspan=3)

# Create 3x3 grid buttons inside board_frame
for i in range(9):
    btn = tk.Button(board_frame, text="", font=("Arial", 24), width=5, height=2,
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3, padx=2, pady=2)
    buttons.append(btn)

# Reset button
reset_btn = tk.Button(root, text="Reset", font=("Arial", 14), command=reset_game)
reset_btn.grid(row=1, column=0, columnspan=3, sticky="nsew", pady=5)

# Radio buttons for choice
choice_var = tk.StringVar(value="")
choice_frame = tk.Frame(root)
choice_frame.grid(row=2, column=0, columnspan=3)

tk.Label(choice_frame, text="Choose Your Symbol:", font=("Arial", 12)).pack(side="left")
tk.Radiobutton(choice_frame, text="X", variable=choice_var, value="X",
               font=("Arial", 12), command=set_choice).pack(side="left")
tk.Radiobutton(choice_frame, text="O", variable=choice_var, value="O",
               font=("Arial", 12), command=set_choice).pack(side="left")

root.mainloop()
