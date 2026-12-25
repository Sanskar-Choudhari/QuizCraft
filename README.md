# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python-based Flashcard and Quiz Trainer developed as part of the SkillMe Python Development Internship. The project helps users improve their knowledge through interactive quizzes, category-based questions, score tracking, and online quiz questions.

This project is developed step by step over different weeks, adding new features and improving the application.

## Project Development

### Week 1 – Basic Quiz Application

In Week 1, I developed a basic terminal-based quiz application using Python.

**Features:**
- Load questions from a text file.
- Display questions one by one.
- Randomize the order of questions.
- Accept answers from users.
- Check answers and calculate scores.
- Display the final score.
- Show incorrect answers.

**Concepts learned:**
- Python basics
- Variables and data types
- Conditional statements
- Loops
- Functions
- File handling
- Random module

### Week 2 – Object-Oriented Programming and Quiz Management

In Week 2, I improved QuizCraft by using Object-Oriented Programming and adding quiz management features.

**Features:**
- Create and manage quiz questions.
- Organize questions into categories or decks.
- Support multiple-choice questions.
- Randomize questions during quizzes.
- Track player scores and attempts.
- Save quiz progress using JSON files.
- Display player statistics and best scores.

**Concepts learned:**
- Classes and objects
- Object-Oriented Programming (OOP)
- Lists and dictionaries
- JSON data handling
- Data storage
- Code organization and reusability

### Week 3 – Online Quiz API Integration

In Week 3, I extended QuizCraft by integrating the Open Trivia Database API to fetch quiz questions from an online source.

**Features:**
- Fetch quiz questions from Open Trivia DB.
- Process API responses in JSON format.
- Display online multiple-choice questions.
- Accept user answers.
- Calculate quiz scores.
- Handle API errors and connection problems.
- Combine online questions with existing quiz functionality.

**Concepts learned:**
- API integration
- HTTP requests using Python
- Requests library
- JSON response handling
- Exception handling
- Working with external data sources

## Technologies Used

- Python 3
- Object-Oriented Programming
- JSON
- File Handling
- Random Module
- Requests Library
- Open Trivia DB API

## API Used

**Open Trivia Database (Open Trivia DB)**

Website: https://opentdb.com/

API documentation: https://opentdb.com/api_config.php

## Project Structure

```text
QuizCraft/
│
├── main.py
├── quiz.py
├── models.py
├── storage.py
├── api_quiz.py
├── questions.txt
├── decks.json
├── progress.json
└── README.md
```

*The file structure may vary depending on your implementation.*

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd QuizCraft
```

3. Install the required library:

```bash
pip install requests
```

4. Run the application:

```bash
python main.py
```

## Learning Outcomes

Through Weeks 1, 2, and 3, I learned:

- Building a quiz application using Python.
- Using loops, functions, and conditional statements.
- Working with files and JSON data.
- Applying Object-Oriented Programming.
- Organizing questions into categories.
- Tracking quiz scores and player progress.
- Integrating an external API.
- Handling errors and processing online data.

## Future Improvements

- Develop a web interface using Flask.
- Add a timer for quizzes.
- Add more quiz categories and difficulty levels.
- Improve the user interface.
- Add more performance statistics.
- Write automated tests.

## Internship Details

- **Internship:** SkillMe
- **Project Name:** QuizCraft – Flashcard & Quiz Trainer
- **Technology:** Python
- **Project Weeks Covered:** Week 1, Week 2, and Week 3
- **Domain:** Python Development

## Author

**Sanskar Choudhari**

---

*This project is developed as part of the SkillMe Python Development Internship. Features listed above should reflect the functionality implemented and tested in the repository.*
