# AU Class Portal

An AI-assisted interactive Virtual Learning Environment (VLE) developed to support digital teaching, learning, assessment, and communication at Adeleke University.

## Overview

AU Class Portal is a web-based academic learning platform developed to provide students and lecturers with a centralized environment for managing academic activities.

The platform brings together course management, learning materials, announcements, quizzes, assignment submissions, communication, and AI-assisted assignment grading.

Its AI grading functionality integrates Google's Gemini API to analyse PDF-based assignment submissions and generate grading results based on the supplied assessment material.

## Key Features

### Student Features
- Account registration, authentication, and profile management.
- Browse and enrol in available courses.
- Access course modules, syllabi, and announcements.
- Attempt and submit quizzes.
- Submit PDF assignments and view grading results.
- Participate in course discussions through the Q&A system.
- Communicate through the platform's inbox and notifications.

### Lecturer Features
- Create and manage courses and course modules.
- Publish announcements and learning materials.
- Create quizzes and assignments.
- Access student submissions.
- Grade assignments using the AI-assisted grading functionality.
- Participate in course discussions and communicate with students.

### AI-Assisted Assignment Grading
- PDF-based assignment submission and processing.
- PDF text extraction and validation.
- Integration with Google's Gemini API for AI-assisted assessment.
- Automated grading results and feedback.

### Administration
- Django administrative interface.
- User and academic content management.
- Centralized platform administration.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| AI Integration | Google Gemini API |
| PDF Processing | PyPDF2 |
| Deployment | Render |
| Version Control | Git and GitHub |

## System Architecture

The application follows a Django-based web architecture. The frontend communicates with the Django backend, which handles application logic, authentication, database operations, and integration with the Gemini API for AI-assisted assignment grading.

A detailed system architecture diagram will be included in this section.

## AI Grading Workflow

1. A lecturer provides the relevant assessment material and marking guide.
2. A student submits an assignment as a PDF.
3. The application validates the uploaded PDF files.
4. PDF text is extracted for processing.
5. The extracted content is submitted to the Gemini API for assessment.
6. The grading result is returned to the application.
7. The result is presented through the portal.

**Note:** AI-assisted grading requires valid Gemini API credentials configured through environment variables.

## Live Demo

[AU Class Portal – Live Application](https://final-year-project-au-class-portal.onrender.com)

## Local Development Setup

### Prerequisites
- Python
- pip
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/ADEBOTE-DANIEL/AU_CLASS_PORTAL.git
cd AU_CLASS_PORTAL
```

Create and activate a virtual environment on Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```cmd
pip install -r requirements.txt
```

Create a `.env` file in the project root and configure the required environment variables:

```env
SECRET_KEY=your_django_secret_key
DEBUG=False
GEMINI_API_KEY=your_gemini_api_key
```

Apply database migrations:

```cmd
python manage.py migrate
```

Start the development server:

```cmd
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

**Important:** Never commit your `.env` file or expose API credentials in the repository.

## Project Background

This application was developed as a final-year research project in partial fulfilment of the requirements for the Bachelor of Science degree in Computer Science at Adeleke University, Ede, Nigeria.

**Research Title:** Development of an Artificial Intelligence-Based Interactive Virtual Learning Environment.

## Developer

**Daniel Adebote**

- GitHub: [ADEBOTE-DANIEL](https://github.com/ADEBOTE-DANIEL)
- LinkedIn: [Daniel Adebote](https://www.linkedin.com/in/daniel-adebote-37101833a)
- Email: dannyadebote16@gmail.com

Developed as an academic software engineering project at Adeleke University.
