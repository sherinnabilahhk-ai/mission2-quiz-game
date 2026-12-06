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


def show_menu():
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


def ask_number(prompt, min_value, max_value):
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

def play_quiz(quizzes):
    """Ask every quiz one by one and return the number of correct answers."""
    if len(quizzes) == 0:
        print("There are no quizzes yet. Add a quiz first.")
        return 0

    correct = 0
    for number, quiz in enumerate(quizzes, start=1):
        print()
        print(f"[Question {number} of {len(quizzes)}]")
        quiz.show()
        user_answer = ask_number("Your answer: ", 1, 4)

        if quiz.is_correct(user_answer):
            print("Correct!")
            correct += 1
        else:
            right_choice = quiz.choices[quiz.answer - 1]
            print(f"Wrong. The answer is {quiz.answer}) {right_choice}")

    print()
    print(f"Result: {correct} / {len(quizzes)} correct")
    return correct


def main():
	quizzes = default_quizzes()

	try:
		while True:
			show_menu()
			choice = ask_number("Choose: ", 1, 5)

			if choice == 1:
				play_quiz(quizzes)
			elif choice == 2:
				print("Add Quiz (coming soon)")
			elif choice == 3:
				print("Quiz List (coming soon)")
			elif choice == 4:
				print("Check Score (coming soon)")
			elif choice == 5:
				print("Goodbye!")
				break
	except (KeyboardInterrupt, EOFError):
		print()
		print("Program stopped. Exiting safely...")


if __name__ == "__main__":
	main()
