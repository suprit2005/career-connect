# Career Connect

Career Connect is a Django-based job portal system that connects job seekers with employers.

## Features
- User Authentication (Job Seekers and Employers)
- Job Posting and Management
- Resume Upload and Parsing
- Application Tracking
- Responsive User Interface

## Technology Stack
- **Backend:** Django (Python)
- **Database:** SQLite (default) / PostgreSQL (production recommended)
- **Frontend:** HTML, CSS, JavaScript (Django Templates)

## Setup Instructions

### Prerequisites
- Python 3.8+
- Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd career_connect
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   *(Add your dependencies to a `requirements.txt` file and run)*
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
   Access the application at `http://127.0.0.1:8000/`.

## License
[MIT License](LICENSE)
