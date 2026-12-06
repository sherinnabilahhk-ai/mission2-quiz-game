markdown
# Mission 2 Quiz Game

## Project Overview
A quiz game that runs in the terminal, built with Python 3 (standard library only).
You can play quizzes, add your own quizzes, see the quiz list, and check your best score.
Quizzes and the best score are saved to a file, so they stay after the program closes.

## Quiz Topic and Why I Chose It
**Topic:** IT and Python basics

I chose this topic because I am learning Python and Git right now, and making quiz questions helps me remember what I learned.

## How to Run
1. Install Python 3.10 or higher.
2. Clone this repository:
	 ```
	 git clone https://github.com/sherinnabilahhk-ai/mission2-quiz-game.git
	 cd mission2-quiz-game
	 ```
3. Run the program:
	 ```
	 python quiz_game.py
	 ```

## Features
1. **Play Quiz** – Answer all quizzes one by one and see your result.
2. **Add Quiz** – Add a new quiz (question, 4 choices, answer number).
3. **Quiz List** – Show all saved quizzes.
4. **Check Score** – Show your best score.
5. **Exit** – Save data and close the program.

Input handling:
- Spaces before and after the input are removed.
- Empty input, text that is not a number, and numbers out of range show a message and ask again.
- Ctrl+C does not crash the program. It saves data and exits safely.
- If `state.json` is missing, the default quizzes are used. If it is broken, the default quizzes are restored.

## File Structure
```
mission2-quiz-game/
├── quiz_game.py   # Main program (Quiz and QuizGame classes)
├── state.json     # Saved data (quizzes and best score)
├── README.md      # Project description
└── .gitignore     # Files that Git should ignore
```

## Data File (state.json)
- **Path:** `state.json` in the project root folder
- **Role:** Stores the quiz list and the best score, so they stay after the program closes
- **Encoding:** UTF-8
- **Structure:**
```json
{
	"quizzes": [
		{
			"question": "Who created the Python programming language?",
			"choices": ["Guido van Rossum", "Linus Torvalds", "Bjarne Stroustrup", "James Gosling"],
			"answer": 1
		}
	],
	"best_score": 7
}
```
- `quizzes`: list of quizzes. `answer` is the number of the correct choice (1–4).
- `best_score`: the highest number of correct answers.
```
Updated from the cloned repository.
