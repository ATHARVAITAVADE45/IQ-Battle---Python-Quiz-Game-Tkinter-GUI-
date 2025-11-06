import tkinter as tk
from tkinter import messagebox, ttk
import random

class QuizGame:
    def __init__(self, root):
        """Initialize the quiz app and set up the main window."""
        self.root = root
        self.root.title("College Exam Quiz Game")
        self.root.geometry("600x550")
        self.root.configure(bg="#f0f0f0")

        # Font styles for consistency
        self.font_large = ("Arial", 16, "bold")
        self.font_medium = ("Arial", 12)
        self.font_small = ("Arial", 10)

        # Questions organized by difficulty level
        self.all_questions = {
            "Easy": [
                {
                    "question": "Which of the following is the correct extension of the Python file?",
                    "options": [".python", ".pl", ".py", ".p"],
                    "answer": ".py"
                },
                {
                    "question": "Which of the following is used to define a block of code in Python language?",
                    "options": ["Indentation", "key", "Brackets", "All of the mentioned"],
                    "answer": "Indentation"
                },
                {
                    "question": "Which of the following functions can help us to find the version of python that we are currently working on?",
                    "options": ["sys.version(0)", "sys.version(1)", "sys.version()", "sys.version"],
                    "answer": "sys.version"
                },
                {
                    "question": "Python supports the creation of anonymous functions at runtime, using a construct called __________'?",
                    "options": ["pi", "anonymous", " lambda", "none of the mentioned"],
                    "answer": " lambda"
                },
                {
                    "question": "Which of the following is not a core data type in Python programming?",
                    "options": [" Tuples", "Lists", " Class", "Dictionary"],
                    "answer": " Class"
                }
            ],
            "Medium": [
                {
                    "question": "Which one of the following is not a keyword in Python language?",
                    "options": ["pass", "eval", "assert", "nonlocal"],
                    "answer": "eval"
                },
                {
                    "question": "In Python, what is the purpose of the 'def' keyword?",
                    "options": ["Define a variable", "Define a function", "Define a class", "Define a loop"],
                    "answer": "Define a function"
                },
                {
                    "question": "To add a new element to a list we use which Python command",
                    "options": ["list1.addEnd(5)", "list1.addLast(5)", "list1.append(5)", "list1.add(5)"],
                    "answer": "list1.append(5)"
                },
                {
                    "question": "What is the maximum possible length of an identifier in Python?",
                    "options": ["79 characters", "31 characters", "63 characters", "none of the mentioned"],
                    "answer": "none of the mentioned"
                },
                {
                    "question": "What is output of print(math.pow(3, 2))?",
                    "options": ["9.0", "None", "9", "None of the mentioned"],
                    "answer": "9.0"
                }
            ],
            "Hard": [
                {
                    "question": "Which of the following is used to open a file in Python for reading and writing?",
                    "options": ["r+", "rw", "a+", "Both a and c"],
                    "answer": "Both a and c"
                },
                {
                    "question": "What does the len() function in Python return?",
                    "options": ["The length of a string", "The number of elements in a list or tuple", "The number of keys in a dictionary", "All of the mentioned"],
                    "answer": "All of the mentioned"
                },
                {
                    "question": "In computer science, what does Big O notation represent?",
                    "options": ["Memory allocation", "Algorithm complexity", "Variable naming", "Code formatting"],
                    "answer": "Algorithm complexity"
                },
                {
                    "question": "Which of the following is the correct way to open a file named “example.txt” in Python for reading?",
                    "options": ["file = open(“example.txt”, “r”)", "file = open(“example.txt”, “read”)", "file = open(“example.txt”, “w”)", "file = open(“example.txt”, “write”)"],
                    "answer": "file = open(“example.txt"
                },
                {
                    "question": "Which of the following is the correct way to import the math module in Python??",
                    "options": ["import math", "include math", "use math", "require math"],
                    "answer": "import math"
                }
            ]
        }

        # Initialize quiz variables
        self.username = ""
        self.difficulty = ""
        self.questions = []
        self.current_question = 0
        self.score = 0
        self.user_answers = []

        # Show the profile setup screen first
        self.show_profile_setup()

    # PROFILE SETUP SCREEN
    def show_profile_setup(self):
        """Display the welcome screen for user setup."""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        # Title
        title_label = tk.Label(
            self.root, text="Welcome to the IQ Battle (Quiz)!",
            font=self.font_large, bg="#f0f0f0", fg="#333"
        )
        title_label.pack(pady=30)

        # Profile input frame
        profile_frame = tk.Frame(self.root, bg="#f0f0f0")
        profile_frame.pack(pady=20)

        # Username input
        username_label = tk.Label(profile_frame, text="Enter your name:", font=self.font_medium, bg="#f0f0f0")
        username_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.username_entry = tk.Entry(profile_frame, font=self.font_medium, width=25)
        self.username_entry.grid(row=0, column=1, padx=10, pady=10)

        # Difficulty selection
        difficulty_label = tk.Label(profile_frame, text="Select difficulty:", font=self.font_medium, bg="#f0f0f0")
        difficulty_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.difficulty_var = tk.StringVar(value="Medium")
        difficulty_combo = ttk.Combobox(
            profile_frame, textvariable=self.difficulty_var, font=self.font_medium,
            width=23, state="readonly", values=("Easy", "Medium", "Hard")
        )
        difficulty_combo.grid(row=1, column=1, padx=10, pady=10)

        # Start button
        start_button = tk.Button(
            self.root, text="Start Quiz", command=self.start_quiz,
            font=self.font_medium, bg="#4CAF50", fg="white", width=20, height=2
        )
        start_button.pack(pady=30)

        # Small instructions
        instructions = tk.Label(
            self.root,
            text="• Easy: 5 questions\n• Medium: 5 questions\n• Hard: 5 questions",
            font=self.font_small, bg="#f0f0f0", justify="left"
        )
        instructions.pack(pady=10)

    # QUIZ SETUP
    def start_quiz(self):
        """Start the quiz after collecting player info."""
        self.username = self.username_entry.get().strip()

        if not self.username:
            messagebox.showwarning("Missing Name", "Please enter your name to begin.")
            return

        self.difficulty = self.difficulty_var.get()
        self.questions = self.all_questions[self.difficulty].copy()
        random.shuffle(self.questions)

        self.current_question = 0
        self.score = 0
        self.user_answers = []

        self.show_quiz_screen()

    # QUIZ INTERFACE
    def show_quiz_screen(self):
        """Display the quiz question screen."""
        for widget in self.root.winfo_children():
            widget.destroy()

        # Player info bar
        user_info = tk.Label(
            self.root,
            text=f"Player: {self.username} | Difficulty: {self.difficulty}",
            font=self.font_small, bg="#f0f0f0", fg="#555"
        )
        user_info.pack(pady=5)

        # Title
        tk.Label(
            self.root, text="College Exam Quiz Game",
            font=self.font_large, bg="#f0f0f0", fg="#333"
        ).pack(pady=10)

        # Question label
        self.question_label = tk.Label(
            self.root, text="", font=self.font_medium, bg="#f0f0f0",
            wraplength=550, justify="left"
        )
        self.question_label.pack(pady=20)

        # Options frame
        self.options_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.options_frame.pack(pady=10)

        self.selected_answer = tk.StringVar()
        self.radio_buttons = []

        # Score display
        self.score_label = tk.Label(self.root, text=f"Score: {self.score}/0", font=self.font_small, bg="#f0f0f0")
        self.score_label.pack(pady=5)

        # Buttons frame
        self.button_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.button_frame.pack(pady=20)

        self.submit_button = tk.Button(
            self.button_frame, text="Submit Answer",
            command=self.submit_answer, font=self.font_small,
            bg="#4CAF50", fg="white", width=15
        )
        self.submit_button.pack(side=tk.LEFT, padx=10)

        self.next_button = tk.Button(
            self.button_frame, text="Next Question",
            command=self.next_question, font=self.font_small,
            bg="#2196F3", fg="white", width=15, state=tk.DISABLED
        )
        self.next_button.pack(side=tk.LEFT, padx=10)

        # Restart button
        self.restart_button = tk.Button(
            self.root, text="Restart Quiz", command=self.show_profile_setup,
            font=self.font_small, bg="#FF9800", fg="white", width=15
        )
        self.restart_button.pack(pady=10)

        self.load_question()

    # QUESTION LOADING
    def load_question(self):
        """Load the current question and its options."""
        if self.current_question < len(self.questions):
            q = self.questions[self.current_question]
            self.question_label.config(text=f"Q{self.current_question + 1}: {q['question']}")

            # Clear previous options
            for widget in self.options_frame.winfo_children():
                widget.destroy()

            self.radio_buttons = []
            self.selected_answer.set("")

            for option in q["options"]:
                rb = tk.Radiobutton(
                    self.options_frame, text=option, variable=self.selected_answer,
                    value=option, font=self.font_small, bg="#f0f0f0", selectcolor="#e0e0e0"
                )
                rb.pack(anchor=tk.W, pady=2)
                self.radio_buttons.append(rb)

            self.submit_button.config(state=tk.NORMAL)
            self.next_button.config(state=tk.DISABLED)
        else:
            self.show_final_score()

    # ANSWER HANDLING
    def submit_answer(self):
        """Check the user's answer and give feedback."""
        if not self.selected_answer.get():
            messagebox.showwarning("No Answer", "Please choose an answer before submitting.")
            return

        correct_answer = self.questions[self.current_question]["answer"]
        user_answer = self.selected_answer.get()

        if user_answer == correct_answer:
            self.score += 1
            messagebox.showinfo("Correct ", "Nice work! You got it right.")
        else:
            messagebox.showerror("Incorrect ", f"Not quite. The correct answer was: {correct_answer}")

        self.user_answers.append(user_answer)
        self.score_label.config(text=f"Score: {self.score}/{self.current_question + 1}")

        self.submit_button.config(state=tk.DISABLED)
        self.next_button.config(state=tk.NORMAL)

    # NEXT QUESTION
    def next_question(self):
        """Move on to the next question."""
        self.current_question += 1
        self.load_question()

    # FINAL SCORE
    def show_final_score(self):
        """Display the user's total score and feedback."""
        percentage = (self.score / len(self.questions)) * 100
        result = (
            f"Quiz Completed, {self.username}!\n\n"
            f"Difficulty: {self.difficulty}\n"
            f"Your Score: {self.score}/{len(self.questions)} ({percentage:.1f}%)\n\n"
        )

        if percentage >= 70:
            result += "Excellent job! You're well-prepared for the exam."
        elif percentage >= 50:
            result += "Nice effort! Review the missed questions to improve."
        else:
            result += "Keep practicing! A little more study will make a big difference."

        messagebox.showinfo("Final Results", result)

        # Hide unnecessary widgets
        self.question_label.pack_forget()
        self.options_frame.pack_forget()
        self.button_frame.pack_forget()
        self.score_label.pack_forget()

        # Show restart button prominently
        self.restart_button.pack(pady=20)


# RUN APPLICATION
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGame(root)
    root.mainloop()
