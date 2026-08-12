🤖 AI Code Debugger

An AI-powered, multi-language code debugging assistant that helps developers identify bugs, understand errors, generate corrected code, and receive improvement suggestions.

📌 Project Overview

Debugging code can be difficult, especially for beginners who may understand that a program is failing but not understand why. The AI Code Debugger provides an interactive interface where users can select a programming language, submit their code, and receive an AI-generated debugging analysis.

The application uses Google Gemini for code analysis and Flask as the backend API. The frontend is built using HTML, CSS, and JavaScript.

🎯 Problem Statement

Developers and students frequently spend significant time identifying syntax errors, runtime errors, logical mistakes, and other programming issues.

This project aims to provide a simple AI-powered debugging assistant that can:

Detect potential bugs and errors.

Explain why an error occurs.

Provide corrected code.

Suggest improvements.

Support multiple programming languages.

Provide beginner-friendly explanations.

✨ Features

🔍 AI Code Debugging

Analyzes submitted source code and identifies potential errors or bugs.

🌐 Multi-Language Support

The application currently supports:

Python

Java

C

C++

JavaScript

TypeScript

C#

Go

PHP

SQL

📝 Error Explanation

Explains the detected issue in simple language so users can understand the root cause.

✅ Corrected Code

Generates a corrected version of the submitted code in the selected programming language.

💡 Improvement Suggestions

Provides recommendations for making the code cleaner, safer, or more maintainable.

⚡ AI-Powered Analysis

Uses Google Gemini to analyze the submitted code and generate the debugging response.

🖥️ Web Interface

Provides a simple browser-based interface for selecting a language, entering code, and viewing the debugging result.

🔐 Secure API Key Handling

The Gemini API key is stored in an environment variable rather than being hardcoded in source code.

🏗️ System Architecture

User
  │
  ▼
Web Interface
(HTML + CSS + JavaScript)
  │
  │ POST /debug
  ▼
Flask Backend
  │
  ▼
AI Debugger Agent
  │
  ▼
Google Gemini API
  │
  ▼
Debugging Analysis
  │
  ├── Bug Identification
  ├── Error Explanation
  ├── Corrected Code
  └── Improvement Suggestions
  │
  ▼
Web Interface

📂 Project Structure

automated-code-debugger/
│
├── app.py
├── agent.py
├── prompts.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md

File Responsibilities

File / Folder

Purpose

app.py

Flask application and API routes

agent.py

Gemini API integration and debugging logic

prompts.py

System prompt and debugging instructions

templates/index.html

Frontend user interface

static/style.css

Frontend styling

requirements.txt

Python dependencies

.env

Environment variables such as the Gemini API key

.gitignore

Prevents sensitive/unnecessary files from being committed

README.md

Project documentation

🛠️ Technologies Used

Backend

Python

Flask

Google GenAI SDK

python-dotenv

Frontend

HTML5

CSS3

JavaScript

AI

Google Gemini 2.5 Flash

Development Tools

Visual Studio Code

Git

GitHub

⚙️ Installation

1. Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd automated-code-debugger

2. Create a virtual environment

Windows:

python -m venv .venv

Activate it:

.venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Configure the Gemini API key

Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Do not commit the .env file to GitHub.

5. Run the application

python app.py

The application will be available at:

http://127.0.0.1:5000

🚀 Usage

Open the application in a browser.

Select the programming language.

Paste the code you want to debug.

Click Debug Code.

Wait for the AI analysis.

Review:

Detected bug or error

Explanation

Corrected code

Improvement suggestions

🔌 API

Debug Endpoint

Endpoint:

POST /debug

Request:

{
  "language": "Python",
  "code": "print(hello)"
}

Successful response:

{
  "success": true,
  "result": "AI-generated debugging analysis"
}

Invalid request response:

{
  "error": "Please provide code."
}

🧪 Testing

The application should be tested with:

Syntax errors

Runtime errors

Logical errors

Correct code

Empty code input

Different supported programming languages

Invalid API requests

Example Python test:

numbers = [1, 2, 3, 4, 5]

for i in range(len(numbers) + 1):
    print(numbers[i])

The debugger should identify the list index problem, explain the cause, and suggest corrected code.

🔒 Security

API keys are stored in environment variables.

.env is excluded through .gitignore.

API keys should never be committed to GitHub.

User input is processed through the backend before being sent to the AI service.

📸 Screenshots

Add project screenshots here after final UI testing.

Recommended screenshots:

Home page

Language selection

Code input

Debugging result

Error handling

Example:

screenshots/
├── home.png
├── debugging-result.png
└── error-handling.png

🌍 Deployment

Deployment URL:

<ADD_DEPLOYMENT_URL_AFTER_DEPLOYMENT>

The deployment link should be updated after the application is deployed and verified.

📋 Assessment Deliverables

Source code

Backend API

AI integration

Multi-language debugging

Frontend interface

Automated tests

Screenshots

GitHub repository

Deployment

Final deployment URL

🔮 Future Enhancements

Possible future improvements include:

Automatic programming-language detection

Syntax highlighting

Copy corrected code button

Download corrected code

Debugging history

Side-by-side original and corrected code

More programming languages

Automated test-case generation

Code quality and complexity analysis

👩‍💻 Author

Andaluri Varshitha

GenAI Assessment Project — Automated Code Debugger Agent

📄 License

This project was developed as an individual GenAI assessment project.