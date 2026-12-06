import json
import os

# state.json is saved in the project root (the same folder as this file)
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")


class Quiz:
	"""One quiz: a question, 4 choices, and the answer number (1-4)."""

	def __init__(self, question, choices, answer):
		self.question = question
		self.choices = choices
		self.answer = answer

	def show(self):
		"""Print the question and the 4 choices."""
		print(f"Q. {self.question}")
		for i, choice in enumerate(self.choices, start=1):
			print(f"   {i}) {choice}")

	def is_correct(self, user_answer):
		"""Return True if the user's answer is correct."""
		return user_answer == self.answer

	def to_dict(self):
		"""Convert the quiz to a dict so it can be saved as JSON."""
		return {"question": self.question, "choices": self.choices, "answer": self.answer}

	@staticmethod
	def from_dict(data):
		"""Create a Quiz from a dict loaded from JSON."""
		return Quiz(data["question"], data["choices"], data["answer"])


def default_quizzes():
	"""Return the default quizzes about IT and Python basics."""
	return [
		Quiz("Who created the Python programming language?",
			 ["Guido van Rossum", "Linus Torvalds", "Bjarne Stroustrup", "James Gosling"], 1),
		Quiz("Which Python data type stores True or False?",
			 ["int", "str", "bool", "list"], 3),
		Quiz("Which Git command saves a snapshot of your changes?",
			 ["git push", "git commit", "git clone", "git pull"], 2),
		Quiz("What does CPU stand for?",
			 ["Central Processing Unit", "Computer Personal Unit",
			  "Central Program Utility", "Control Processing User"], 1),
		Quiz("Which symbol starts a comment in Python?",
			 ["//", "<!--", "#", "/*"], 3),
		Quiz("Which keyword is used to define a function in Python?",
			 ["func", "function", "define", "def"], 4),
		Quiz("What does HTML stand for?",
			 ["HyperText Markup Language", "High Tech Modern Language",
			  "Home Tool Markup Language", "Hyperlink Text Making Language"], 1),
	]


class QuizGame:
	"""Manages the whole game: menu, quizzes, best score, and saving/loading."""

	def __init__(self):
		self.quizzes = []
		self.best_score = 0
		self.load()

	# ---------- Save / load (state.json) ----------

	def load(self):
		"""Load quizzes and best score from state.json."""
		if not os.path.exists(STATE_FILE):
			print("No save file found. Using the default quizzes.")
			self.quizzes = default_quizzes()
			self.best_score = 0
			return

		try:
			with open(STATE_FILE, "r", encoding="utf-8") as f:
				data = json.load(f)
			self.quizzes = [Quiz.from_dict(q) for q in data["quizzes"]]
			self.best_score = int(data["best_score"])
		except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
			print("The save file is broken. Restoring the default quizzes.")
			self.quizzes = default_quizzes()
			self.best_score = 0
			self.save()

	def save(self):
		"""Save quizzes and best score to state.json."""
		data = {
			"quizzes": [q.to_dict() for q in self.quizzes],
			"best_score": self.best_score,
		}
		try:
			with open(STATE_FILE, "w", encoding="utf-8") as f:
				json.dump(data, f, ensure_ascii=False, indent=2)
		except OSError as e:
			print(f"Could not save the file: {e}")

	# ---------- Input helpers ----------

	def ask_number(self, prompt, min_value, max_value):
		"""Ask until the user types a valid number between min_value and max_value."""
		while True:
			text = input(prompt).strip()
			if text == "":
				print("Input is empty. Please type a number.")
				continue
			try:
				number = int(text)
			except ValueError:
				print(f"Invalid input. Enter a number from {min_value} to {max_value}.")
				continue
			if number < min_value or number > max_value:
				print(f"Out of range. Enter a number from {min_value} to {max_value}.")
				continue
			return number

	def ask_text(self, prompt):
		"""Ask until the user types some text (not empty)."""
		while True:
			text = input(prompt).strip()
			if text == "":
				print("Input is empty. Please type something.")
				continue
			return text

	# ---------- Menu features ----------

	def show_menu(self):
		print()
		print("=" * 40)
		print("My Quiz Game")
		print("=" * 40)
		print("1. Play Quiz")
		print("2. Add Quiz")
		print("3. Quiz List")
		print("4. Check Score")
		print("5. Exit")
		print("=" * 40)

	def play_quiz(self):
		"""Ask every quiz one by one, then update the best score."""
		if len(self.quizzes) == 0:
			print("There are no quizzes yet. Add a quiz first.")
			return

		correct = 0
		for number, quiz in enumerate(self.quizzes, start=1):
			print()
			print(f"[Question {number} of {len(self.quizzes)}]")
			quiz.show()
			user_answer = self.ask_number("Your answer: ", 1, 4)
			if quiz.is_correct(user_answer):
				print("Correct!")
				correct += 1
			else:
				right_choice = quiz.choices[quiz.answer - 1]
				print(f"Wrong. The answer is {quiz.answer}) {right_choice}")

		print()
		print(f"Result: {correct} / {len(self.quizzes)} correct")
		if correct > self.best_score:
			self.best_score = correct
			print("New best score!")
			self.save()

	def add_quiz(self):
		"""Ask for a new quiz, add it to the list, and save it."""
		print()
		print("Add a new quiz")
		question = self.ask_text("Question: ")
		choices = []
		for i in range(1, 5):
			choices.append(self.ask_text(f"Choice {i}: "))
		answer = self.ask_number("Answer number (1-4): ", 1, 4)

		self.quizzes.append(Quiz(question, choices, answer))
		self.save()
		print(f"The quiz was added and saved. Total quizzes: {len(self.quizzes)}")

	def show_list(self):
		"""Show all saved quizzes."""
		if len(self.quizzes) == 0:
			print("There are no quizzes yet. Add a quiz first.")
			return
		print()
		print(f"Quiz List (total: {len(self.quizzes)})")
		for number, quiz in enumerate(self.quizzes, start=1):
			print(f"{number}. {quiz.question}")

	def check_score(self):
		"""Show the best score."""
		if self.best_score == 0:
			print("No best score yet. Play a quiz first!")
		else:
			print(f"Best score: {self.best_score} correct")

	# ---------- Main loop ----------

	def run(self):
		try:
			while True:
				self.show_menu()
				choice = self.ask_number("Choose: ", 1, 5)
				if choice == 1:
					self.play_quiz()
				elif choice == 2:
					self.add_quiz()
				elif choice == 3:
					self.show_list()
				elif choice == 4:
					self.check_score()
				elif choice == 5:
					self.save()
					print("Goodbye!")
					break
		except (KeyboardInterrupt, EOFError):
			print()
			print("Program stopped. Saving and exiting safely...")
			self.save()


if __name__ == "__main__":
	game = QuizGame()
	game.run()
