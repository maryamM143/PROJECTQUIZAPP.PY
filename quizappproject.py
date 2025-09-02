import tkinter as tk
from tkinter import messagebox

# Questions, options, aur answers
questions = [
    {
        "question": "What is Sidrat al-Muntaha?",
        "options": ["A lote tree of the farthest boundary", "Drink for the people of Jannah", "Food for the people of Jannah","An olive tree of the farthest boundary"],
        "answer": 0
    },
    {
        "question": "What is the virtue of reciting Ayatul Kursi before going to bed at night to sleep?",
        "options": ["You are protected from harm till sunrise", "Gives you strength", "House in Jannah", "Takes away hunger"],
        "answer": 0
    },
    {
        "question": "What does Zam Zam mean?",
        "options": ["drink", "water well", "stop", "Holy water"],
        "answer": 2
    }
]

# Global variables
current_question = 0
score = 0

def load_question():
    """Show current question and options"""
    global current_question
    q = questions[current_question]
    question_label.config(text=q["question"])

    for i, option in enumerate(q["options"]):
        option_buttons[i].config(text=option, state="normal")

def check_answer(choice):
    """Check if the selected option is correct"""
    global current_question, score
    correct_answer = questions[current_question]["answer"]

    if choice == correct_answer:
        score += 1
        messagebox.showinfo("Correct", "✅ Correct Answer!")
    else:
        correct_text = questions[current_question]["options"][correct_answer]
        messagebox.showerror("Incorrect", f"❌ Incorrect! Correct Answer: {correct_text}")

    # Move to next question
    current_question += 1
    if current_question < len(questions):
        load_question()
    else:
        messagebox.showinfo("Quiz Finished", f"🎯 Your final score is {score} out of {len(questions)}")
        root.destroy()

# Tkinter Window
root = tk.Tk()
root.title("Quiz App")
root.geometry("500x400")
root.resizable(False, False)

# Question Label
question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=450, justify="center")
question_label.pack(pady=30)

# Option Buttons
option_buttons = []
for i in range(4):
    btn = tk.Button(root, text="", font=("Arial", 14), width=40, command=lambda i=i: check_answer(i))
    btn.pack(pady=5)
    option_buttons.append(btn)

# Load first question
load_question()

# Run app
root.mainloop()