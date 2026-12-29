# AU Class Portal — AI-Assisted Virtual Learning Environment

AU Class Portal is an AI-assisted interactive Virtual Learning Environment (VLE) developed to support digital teaching, learning, assessment, and communication at Adeleke University.

The platform provides students and lecturers with a centralized academic environment for managing courses, accessing learning materials, conducting assessments, communicating, and processing assignments through AI-assisted grading.

## Live Application

- **Live Demo:** https://final-year-project-au-class-portal.onrender.com
- **Source Code:** https://github.com/ADEBOTE-DANIEL/AU_CLASS_PORTAL
- **Deployment:** Render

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
- Use AI-assisted assignment grading.
- Participate in course discussions and communicate with students.

### AI-Assisted Assignment Grading
- PDF-based assignment submission and processing.
- PDF text extraction using PyPDF2.
- Integration with Google's Gemini API for AI-assisted assessment.
- Automated grading results and feedback.

AI-assisted grading requires valid Gemini API credentials configured through environment variables.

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

AU Class Portal follows a Django-based web application architecture.

Students and lecturers access the platform through its browser-based interface, developed with HTML, CSS, and JavaScript. Django handles authentication, application logic, academic activities, and database operations.

SQLite provides the application's database storage. For AI-assisted assignment grading, uploaded PDF documents are processed using PyPDF2, and the extracted content is sent to Google's Gemini API for assessment. The resulting grading information is returned to the application.

### Architecture Diagram

```mermaid
flowchart TB
    subgraph USERS["Platform Users"]
        STUDENT["Students"]
        LECTURER["Lecturers"]
        ADMIN["Administrator"]
    end

    subgraph FRONTEND["Web Interface"]
        UI["HTML + CSS + JavaScript<br/>Browser Interface"]
    end

    subgraph DJANGO["Django Application — Render"]
        AUTH["Authentication<br/>User Profiles"]
        ACADEMIC["Academic Management<br/>Courses, Modules, Quizzes"]
        COMM["Communication<br/>Announcements, Inbox, Q&A"]
        ASSIGN["Assignment Management<br/>Submissions and Results"]
        PDF["PDF Processing<br/>PyPDF2"]
        GRADING["AI Grading Integration"]
        DJADMIN["Django Admin"]
    end

    DB[("SQLite Database")]

    GEMINI["Google Gemini API<br/>AI-Assisted Assessment"]

    STUDENT --> UI
    LECTURER --> UI
    ADMIN --> DJADMIN

    UI <-->|"HTTP Requests and Responses"| AUTH
    UI <-->|"Platform Operations"| ACADEMIC
    UI <-->|"Communication"| COMM
    UI <-->|"Assignment Submission and Results"| ASSIGN

    AUTH --> DB
    ACADEMIC --> DB
    COMM --> DB
    ASSIGN --> DB
    DJADMIN --> DB

    ASSIGN --> PDF
    PDF --> GRADING
    GRADING <-->|"Assessment Request and Result"| GEMINI
    GRADING --> DB
    DJADMIN --> DJANGO
```

## AI Grading Workflow

1. A lecturer provides the relevant assessment material and marking guide.
2. A student submits an assignment as a PDF.
3. The application validates the uploaded PDF.
4. PyPDF2 extracts the relevant text for processing.
5. The extracted content is submitted to the Gemini API for assessment.
6. The grading result is returned to the application.
7. The result is presented through the portal.

**Note:** AI-assisted grading requires valid Gemini API credentials configured through environment variables. Never commit API keys or private credentials to the repository.

## Local Development Setup

### Prerequisites
- Python
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/ADEBOTE-DANIEL/AU_CLASS_PORTAL.git
cd AU_CLASS_PORTAL
```

### 2. Create and activate a virtual environment

On Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```cmd
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure the required environment variables:

```env
SECRET_KEY=your_django_secret_key
DEBUG=False
GEMINI_API_KEY=your_gemini_api_key
```

Use valid credentials and the appropriate development settings for your environment. Never commit your `.env` file or expose API credentials in the repository.

### 5. Apply database migrations

```cmd
python manage.py migrate
```

### 6. Start the development server

```cmd
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

## Project Background

AU Class Portal was developed as a final-year research project in partial fulfilment of the requirements for the Bachelor of Science degree in Computer Science at Adeleke University, Ede, Nigeria.

**Research Title:** Development of an Artificial Intelligence-Based Interactive Virtual Learning Environment.

## Developer

**Daniel Adebote**

- GitHub: [ADEBOTE-DANIEL](https://github.com/ADEBOTE-DANIEL)
- LinkedIn: [Daniel Adebote](https://www.linkedin.com/in/daniel-adebote-37101833a)
- Email: dannyadebote16@gmail.com

Developed as an academic software engineering project at Adeleke University.
