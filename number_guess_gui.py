# Number Guessing Game with GUI
# Date: 06-10-2025

import tkinter as tk
from tkinter import ttk, messagebox
import random

class NumberGuessingGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Number Guessing Game")
        self.geometry("500x400") # set a fixed size for the window
        self.resizable(False, False)
        self.configure(bg="#f8fafc") # background color

        # styles for the widgets
        self.style = ttk.Style()
        self.style.configure("TButton", font=("Segoe UI", 10, "bold"))
        self.style.configure("TLabel", font=("Segoe UI", 11))
        self.style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"))

        # --- Game Variables ---
        self.numberToGuess = 0 # the secret number the user has to find
        self.attempts = 0 # how many times the user has guessed
        self.max_range = 100 # the highest possible number
        self.gameIsActive = False # a flag to check if the game is running

        # run the function to create all the buttons and labels
        self.create_widgets()

    def create_widgets(self):
        # This function puts all the stuff on the screen.

        # Main title label
        header = ttk.Label(self, text="🎮 Number Guessing Game", style="Header.TLabel")
        header.pack(pady=10)

        # Difficulty dropdown
        difficultyLabel = ttk.Label(self, text="Select Difficulty:")
        difficultyLabel.pack(pady=5)
        self.difficulty_selector = ttk.Combobox(self, values=["Easy (1–20)", "Medium (1–50)", "Hard (1–100)"], state="readonly", width=20)
        self.difficulty_selector.current(0) # set default to Easy
        self.difficulty_selector.pack()

        # the "Start" button
        startButton = ttk.Button(self, text="Start Game ▶", command=self.start_game)
        startButton.pack(pady=10)

        # A frame to hold the main game stuff (entry box and check button)
        self.gameFrame = ttk.Frame(self)
        self.gameFrame.pack(pady=10)

        # Label for the guess entry box
        guessLabel = ttk.Label(self.gameFrame, text="Enter your guess:")
        guessLabel.grid(row=0, column=0, padx=5)

        # The entry box for the user's guess
        self.guessEntry = ttk.Entry(self.gameFrame, width=10)
        self.guessEntry.grid(row=0, column=1)

        # The "Check" button to see if the guess is right
        checkButton = ttk.Button(self.gameFrame, text="Check", command=self.check_guess)
        checkButton.grid(row=0, column=2, padx=5)

        # This label gives feedback like "Too high!" or "Too low!"
        self.feedbackLabel = ttk.Label(self, text="", font=("Segoe UI", 12, "bold"))
        self.feedbackLabel.pack(pady=10)

        # This label shows the number of attempts
        self.attemptsLabel = ttk.Label(self, text="Attempts: 0")
        self.attemptsLabel.pack(pady=5)

        # The "Reset" button
        reset_button = ttk.Button(self, text="Reset Game 🔁", command=self.ResetGame) # oops, mixed case
        reset_button.pack(pady=10)

    def start_game(self):
        # This function starts a new game
        self.gameIsActive = True # set the game flag to active!
        difficulty_level = self.difficulty_selector.get()

        # Set the number range based on difficulty
        if "Easy" in difficulty_level:
            self.max_range = 20
        elif "Medium" in difficulty_level:
            self.max_range = 50
        elif "Hard" in difficulty_level:
            self.max_range = 100

        # Pick a random number
        self.numberToGuess = random.randint(1, self.max_range)
        # the line below is for testing so I know the answer :)
        print(f"DEBUG: The number to guess is {self.numberToGuess}")

        # Reset everything for the new game
        self.attempts = 0
        self.feedbackLabel.config(text=f"Game On! Guess a number from 1 to {self.max_range}.", foreground="#2563eb")
        self.attemptsLabel.config(text="Attempts: 0")
        self.guessEntry.delete(0, tk.END) # clear the entry box

    def check_guess(self):
        # This function checks if the user's guess is correct.
        if self.gameIsActive == False:
            messagebox.showinfo("Start Game", "You have to start the game first!")
            return

        # Get the guess from the entry box
        try:
            user_guess = int(self.guessEntry.get())
        except ValueError:
            messagebox.showerror("Bad Input", "That's not a number! Please enter a number.")
            return

        # Add 1 to the attempts counter
        self.attempts = self.attempts + 1
        self.attemptsLabel.config(text=f"Attempts: {self.attempts}")

        # Compare the guess to the secret number
        if user_guess < 1 or user_guess > self.max_range:
            self.feedbackLabel.config(text=f"Whoops! Your guess must be between 1 and {self.max_range}.", foreground="red")
        elif user_guess < self.numberToGuess:
            self.feedbackLabel.config(text="Too low! Try a higher number.", foreground="orange")
        elif user_guess > self.numberToGuess:
            self.feedbackLabel.config(text="Too high! Try a lower number.", foreground="orange")
        else: # The guess is correct!
            self.feedbackLabel.config(text=f"🎉 Correct! You got it in {self.attempts} tries.", foreground="green")
            messagebox.showinfo("You Win!", f"You guessed it! The number was {self.numberToGuess}.\nIt took you {self.attempts} attempts.")
            self.gameIsActive = False # game is over

    def ResetGame(self):
        # This function resets the game to the beginning state.
        self.gameIsActive = False
        self.feedbackLabel.config(text="Game reset. Pick a difficulty and start again.", foreground="grey")
        self.attemptsLabel.config(text="Attempts: 0")
        self.guessEntry.delete(0, tk.END)
        self.numberToGuess = 0
        self.attempts = 0

# This is the standard way to run a tkinter app
if __name__ == "__main__":
    app = NumberGuessingGame()
    app.mainloop()