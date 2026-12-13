Study Session API - backend for tracking study sessions.

## Setup

1. Clone repository:
   git clone https://github.com/waynealyshabirge-tech/study-session-api.git

2. Change into the project folder:
   cd study-session-api

3. (Optional) Create and activate a virtual environment.

4. Install dependencies:
   pip install -r requirements.txt

5. Run the application:
   flask run

## Environment variables

This project uses a `.env` file for local config.

1. Copy the example file:
    cp .env.example .env

2. Open `.env` and fill in the real values for each variable.

The `.env.example` file lists all required environment variables.  The real `.env` file should **not** be committed to Git.

## Migrations

• database migrations will be documented later when the first model is added

• Flask-Migrate is what will be used
