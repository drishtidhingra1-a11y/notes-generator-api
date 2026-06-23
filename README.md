Notes Generator API

A FastAPI-based REST API that generates structured study notes using the Groq Large Language Model (LLM).

This project demonstrates how to build an AI-powered backend application using FastAPI, Pydantic, prompt engineering, environment variables, and LLM integration.



Features

* Generate notes on any topic
* Choose the difficulty level
* Control the length of generated notes
* FastAPI REST API
* Groq LLM integration
* Modular project structure
* Environment variable support for API security

⸻

Tech Stack

* Python
* FastAPI
* Pydantic
* Groq API
* Uvicorn
* Python Dotenv

⸻

Project Structure

notes_generator/
│
├── main.py
├── llm_client.py
├── prompts.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env

⸻

Installation

Clone the Repository

git clone https://github.com/drishtidhingra1-a11y/notes-generator-api.git
cd notes-generator-api

Create a Virtual Environment

python -m venv venv

Activate the environment:

macOS/Linux

source venv/bin/activate

Windows

venv\Scripts\activate

Install Dependencies

pip install -r requirements.txt

⸻

Environment Variables

Create a .env file in the project root.

GROQ_API_KEY=your_api_key_here



⸻

Running the Application

Start the FastAPI server:

uvicorn main:app --reload

The application will be available at:

http://127.0.0.1:8000

⸻

API Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

⸻

Example Request

Generate Notes

POST /notes

Request Body:

{
  "topic": "Python Programming",
  "level": "Beginner",
  "length": "Detailed"
}

Example Response:

{
  "notes": "Generated notes on Python Programming..."
}

⸻

What I Learned

Through this project, I learned:

* Building REST APIs with FastAPI
* Request validation using Pydantic
* Working with environment variables
* Integrating Large Language Models (LLMs)
* Prompt engineering fundamentals
* API testing using Swagger UI
* Version control using Git and GitHub

⸻

Future Improvements

* User authentication
* PDF export of notes
* Multiple note formats
* Save generated notes to a database
* Frontend interface using React

⸻

Author

Drishti Dhingra

Computer Science Student | Learning FastAPI, Python, DSA, and Generative AI