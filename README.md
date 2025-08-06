# Flask App

## Setup Instructions

1. Clone the repository.
2. Navigate to the project directory.
3. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```
4. Activate the virtual environment:
   - On macOS and Linux:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     .\venv\Scripts\activate
     ```
5. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Copy `.env.example` to `.env` and modify if necessary.

## Running the Application

1. Ensure the virtual environment is activated.
2. Run the Flask application:
   ```bash
   flask run
   ```
3. Access the application in your browser at `http://localhost:5000`.

## API Endpoints

- `GET /`: Returns a welcome message.
- `POST /api/data`: Accepts JSON data and returns it back.