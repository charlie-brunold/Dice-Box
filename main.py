import random as r
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        return r.randint(1, self.sides)

    def __str__(self):
        return f"Die with {self.sides} sides"
    
    def __repr__(self):
        return f"Die({self.sides})"

class DiceGUI:
    def __init__(self):
        self.die = Die()
        self.roll_history = []
        
        self.root = tk.Tk()
        self.root.title("Dice Rolling Simulator")
        self.root.geometry("400x300")
        
        self.create_widgets()
        
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="Dice Rolling Simulator", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        ttk.Label(main_frame, text="Die sides:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.sides_var = tk.StringVar(value="6")
        sides_entry = ttk.Entry(main_frame, textvariable=self.sides_var, width=10)
        sides_entry.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        ttk.Button(main_frame, text="Set Die", command=self.set_die).grid(row=2, column=0, columnspan=2, pady=10)
        
        self.roll_button = ttk.Button(main_frame, text="Roll Dice", command=self.roll_dice)
        self.roll_button.grid(row=3, column=0, columnspan=2, pady=10)
        
        ttk.Label(main_frame, text="Last Roll:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.last_roll_var = tk.StringVar(value="-")
        ttk.Label(main_frame, textvariable=self.last_roll_var, font=("Arial", 14, "bold")).grid(row=4, column=1, sticky=tk.W, pady=5)
        
        ttk.Label(main_frame, text="Total Rolls:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.total_rolls_var = tk.StringVar(value="0")
        ttk.Label(main_frame, textvariable=self.total_rolls_var).grid(row=5, column=1, sticky=tk.W, pady=5)
        
        ttk.Label(main_frame, text="Average:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.average_var = tk.StringVar(value="-")
        ttk.Label(main_frame, textvariable=self.average_var).grid(row=6, column=1, sticky=tk.W, pady=5)
        
        ttk.Button(main_frame, text="Reset", command=self.reset).grid(row=7, column=0, pady=20)
        ttk.Button(main_frame, text="Show Histogram", command=self.show_histogram).grid(row=7, column=1, pady=20)
        
    def set_die(self):
        try:
            sides = int(self.sides_var.get())
            if sides < 2:
                raise ValueError("Die must have at least 2 sides")
            self.die = Die(sides)
            self.reset()
        except ValueError:
            tk.messagebox.showerror("Error", "Please enter a valid number of sides (2 or more)")
            
    def roll_dice(self):
        result = self.die.roll()
        self.roll_history.append(result)
        
        self.last_roll_var.set(str(result))
        self.total_rolls_var.set(str(len(self.roll_history)))
        
        if self.roll_history:
            avg = sum(self.roll_history) / len(self.roll_history)
            self.average_var.set(f"{avg:.2f}")
            
    def reset(self):
        self.roll_history = []
        self.last_roll_var.set("-")
        self.total_rolls_var.set("0")
        self.average_var.set("-")
        
    def show_histogram(self):
        if not self.roll_history:
            tk.messagebox.showwarning("Warning", "No rolls to display. Roll the dice first!")
            return
            
        plt.figure(figsize=(8, 6))
        plt.hist(self.roll_history, bins=range(1, self.die.sides + 2), edgecolor='black', alpha=0.7)
        plt.title(f'Histogram of {len(self.roll_history)} Dice Rolls ({self.die.sides}-sided die)')
        plt.xlabel('Dice Value')
        plt.ylabel('Frequency')
        plt.grid(axis='y', alpha=0.75)
        
        if len(self.roll_history) > 0:
            avg = sum(self.roll_history) / len(self.roll_history)
            plt.axvline(avg, color='r', linestyle='dashed', linewidth=2, label=f'Average: {avg:.2f}')
            plt.legend()
            
        plt.tight_layout()
        plt.show()
        
    def run(self):
        self.root.mainloop()

def console_mode():
    numrolls = 0
    total = 0

    print(f"Welcome to the Dice Rolling Simulator!")
    print(f"Creating die...")
    die = Die()
    print(f"{die}")
    print(f"Rolling the dice...")

    for i in range(1000):
        print(f"Roll {i + 1}: ", end="")
        result = die.roll()
        print(result)
        total += result
        numrolls += 1

    print("Thanks for playing!")
    print(f"Total rolls: {numrolls}")
    print(f"Total value of rolls: {total}")
    print(f"Average value per roll: {total / numrolls:.2f}")

    plt.hist([die.roll() for _ in range(1000)], bins=20, edgecolor='black')
    plt.title('Histogram of Dice Rolls')
    plt.xlabel('Dice Value')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.axvline(total / numrolls, color='r', linestyle='dashed', linewidth=1)
    plt.text(total / numrolls + 0.5, 50, f'Avg: {total / numrolls:.2f}', color='red')
    plt.tight_layout()
    plt.show()

def main():
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--console':
        console_mode()
    else:
        gui = DiceGUI()
        gui.run()

if __name__ == "__main__":
    main()