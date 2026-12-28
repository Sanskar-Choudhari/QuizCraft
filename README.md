# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python-based Flashcard and Quiz Trainer developed as part of the SkillMe internship project. It helps users test and improve their knowledge through interactive quizzes, category-based questions, score tracking, and online quiz integration.

The project is developed over four weeks, starting with a basic command-line quiz application and gradually adding quiz management, API integration, and a web-based interface.

## Project Development

### Week 1 – Basic Quiz Application

In Week 1, a basic command-line quiz application was developed using Python.

**Features:**
- Displays questions to the user.
- Loads questions from a text file.
- Randomizes the order of questions.
- Accepts and checks user answers.
- Calculates and displays the final score.
- Shows incorrect answers for review.

**Concepts Used:**
- Python basics
- Variables and data types
- Conditional statements
- Loops and functions
- File handling
- Random module

### Week 2 – Object-Oriented Programming and Quiz Management

In Week 2, the project was improved using object-oriented programming and quiz management features.

**Features:**
- Organizes questions into categories or decks.
- Supports multiple-choice questions.
- Uses classes and objects to manage quiz data.
- Randomizes questions during quizzes.
- Tracks player scores and quiz attempts.
- Saves progress using JSON files.
- Displays player statistics and best scores.

**Concepts Used:**
- Object-Oriented Programming (OOP)
- Classes and objects
- Lists and dictionaries
- JSON data handling
- File storage
- Code organization

### Week 3 – Online Quiz API Integration

In Week 3, online quiz functionality was introduced using the Open Trivia Database (Open Trivia DB) API.

**Features:**
- Fetches quiz questions from an online API.
- Retrieves multiple-choice questions.
- Processes API responses in JSON format.
- Displays online questions to the user.
- Accepts answers and calculates scores.
- Handles API and connection errors.
- Extends the quiz experience with online questions.

**Concepts Used:**
- API integration
- HTTP requests
- Python Requests library
- JSON response handling
- Exception handling
- Working with external data

### Week 4 – Flask Web Application and Testing

In Week 4, the project is extended into a web-based quiz application using Flask.

**Features:**
- Creates a web interface for QuizCraft.
- Allows users to access quizzes through a browser.
- Displays quiz questions and answer options on web pages.
- Processes user answers.
- Displays quiz results and scores.
- Connects the web interface with the quiz functionality.
- Tests application features and fixes errors.

**Concepts Used:**
- Flask framework
- Web application development
- HTML and CSS
- Python routing
- Frontend and backend integration
- Application testing and debugging

## Technologies Used

- **Programming Language:** Python
- **Web Framework:** Flask
- **Frontend:** HTML and CSS
- **Libraries:** Random, JSON, Requests
- **Data Storage:** Text files and JSON files
- **Online API:** Open Trivia Database (Open Trivia DB)

## Project Structure

```text
QuizCraft/
│
├── main.py
├── quiz.py
├── models.py
├── storage.py
├── api_quiz.py
├── app.py
├── templates/
│   ├── index.html
│   ├── quiz.html
│   └── result.html
├── static/
│   └── style.css
├── questions.txt
├── decks.json
├── progress.json
└── README.md
```

*This is an example structure. Update it to match your actual project files.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd QuizCraft
```

### 3. Install Required Libraries

```bash
pip install flask requests
```

### 4. Run the Application

For the Flask web application:

```bash
python app.py
```

Open the local URL displayed in your terminal in a web browser.

If you want to run the command-line version, use:

```bash
python main.py
```

*Use the commands that match your actual filenames and application setup.*

## Learning Outcomes

Through this project, I learned:

- Python programming fundamentals.
- Working with loops, functions, and conditional statements.
- Reading and writing files.
- Applying object-oriented programming.
- Organizing questions into categories and decks.
- Saving and tracking quiz progress using JSON.
- Integrating external APIs into Python applications.
- Handling API responses and errors.
- Developing web applications using Flask.
- Connecting frontend pages with backend Python code.
- Testing and debugging application functionality.
- Managing and documenting a project using GitHub.

## Future Improvements

- Add user registration and login.
- Add more quiz categories and question sets.
- Improve the flashcard review mode.
- Add a timer for quizzes.
- Improve player statistics and progress tracking.
- Add a leaderboard.
- Improve the user interface and mobile responsiveness.

## Internship Details

**Project Name:** QuizCraft – Flashcard & Quiz Trainer  
**Organization:** SkillMe  
**Project Duration:** 4 Weeks  
**Developer:** Sanskar Choudhari  
**Programming Language:** Python

---

Thank you for checking out **QuizCraft – Flashcard & Quiz Trainer!**

---

*This project is developed as part of the SkillMe Python Development Internship. Features listed above should reflect the functionality implemented and tested in the repository.*
