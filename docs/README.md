# AI Study Assistant

## Project Description

AI Study Assistant is a full-stack AI-powered web application for students. Users can create study notes, manage quiz questions, and use AI features to summarize notes and generate quiz questions.

## Target Users

This app is designed for students who want to organize their study notes and practice with quiz questions.

## AI Features

The app includes two AI-powered endpoints:

1. `/ai/summarize` - summarizes study notes
2. `/ai/generate-quiz` - generates quiz questions from study notes

The AI features are designed to use the user's study data, making the app more useful than a generic chatbot.

## Database Models

The backend uses two database models:

1. `Note`
   - id
   - title
   - content

2. `Quiz`
   - id
   - question
   - answer
   - note_id

A Note can have multiple Quiz questions.

## Backend API Endpoints

- `GET /notes`
- `POST /notes`
- `PUT /notes/{note_id}`
- `DELETE /notes/{note_id}`

- `GET /quizzes`
- `POST /quizzes`
- `PUT /quizzes/{quiz_id}`
- `DELETE /quizzes/{quiz_id}`

- `POST /ai/summarize`
- `POST /ai/generate-quiz`

- `GET /`

## Technologies Used

- FastAPI
- SQLAlchemy
- Alembic
- SQLite for local development
- Claude API
- Python
- Uvicorn

## Current Status

The backend is running successfully. The API documentation is available at:

http://127.0.0.1:8000/docs