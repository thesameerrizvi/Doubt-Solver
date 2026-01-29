## Student Doubt Solver – AI Powered Web App

Student Doubt Solver is an AI-powered web application designed to help students resolve academic doubts instantly. The application allows users to submit questions in natural language and receive accurate, AI-generated responses. It is built using Python and Flask and integrates Google Gemini for intelligent answer generation.

## Key Features

AI-based doubt solving using Google Gemini

Simple and intuitive text-based question input

Persistent storage of doubts and answers using SQLite

Clean and responsive user interface

Secure handling of API keys via environment variables

Deployed using a production-grade server (Gunicorn)

## Tech Stack

Backend: Python, Flask

AI Model: Google Gemini (Google AI Studio API)

Database: SQLite

Server: Gunicorn

Frontend: HTML, CSS

Deployment Platform: Render

## Project Structure
doubt-solver/
├── app.py
├── requirements.txt
├── database.db
├── templates/
├── static/
└── README.md

## How It Works

The student enters a question on the web interface

The backend sends the query to the Gemini AI model

The AI generates a relevant response

The question and answer are stored in the database

Users can view previously asked doubts
