# AI Resume Analyzer

A Flask-based web application that analyzes resumes using AI to provide intelligent feedback and career guidance. Users can sign up, upload their resumes, and receive AI-powered analysis including skills assessment, missing skills identification, career roadmap, and interview preparation questions.

## Features

- **User Authentication**: Secure signup and login system
- **Resume Analysis**: AI-powered resume analysis using OpenAI GPT-4
- **Resume Upload**: Support for PDF and DOCX file formats
- **Skills Assessment**: Identifies existing skills relevant to the user's career goal
- **Gap Analysis**: Identifies missing skills needed for the target role
- **Career Roadmap**: Generates a customized learning roadmap
- **Interview Preparation**: Provides relevant interview questions
- **Analysis History**: Track all previous resume analyses
- **Professional UI**: Responsive design with modern aesthetics

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Jinja2 templating
- **AI**: OpenAI GPT-4 API
- **File Handling**: PyPDF2 (PDF), python-docx (DOCX)
- **Server**: Waitress WSGI server

## Project Structure

```
AI_resume_analyser/
├── app.py                 # Main Flask application
├── db.py                  # Database configuration
├── models.py              # SQLAlchemy models (User, Report)
├── ai.py                  # AI analysis logic with OpenAI integration
├── requirements.txt       # Python dependencies
├── templates/
│   ├── base.html         # Base template with styling
│   ├── landing.html      # Landing page with feature showcase
│   ├── signup.html       # User registration
│   ├── login.html        # User login
│   ├── dashboard.html    # Main analysis interface
│   └── history.html      # Analysis history
└── static/
    └── style.css         # Stylesheet
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Siddharth-Anand-hub/Vocational-Training.git
   cd Vocational-Training/AI_resume_analyser
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up OpenAI API key** (optional for mock data):
   ```bash
   set OPENAI_API_KEY=your_api_key_here  # On Windows
   export OPENAI_API_KEY=your_api_key_here  # On Linux/Mac
   ```

## Running the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

1. **Create an Account**: 
   - Click "Get Started" on the landing page
   - Fill in username, email, and password
   - Submit to create account

2. **Login**:
   - Enter your credentials
   - Click "Login"

3. **Analyze Resume**:
   - On dashboard, either paste your resume text or upload a PDF/DOCX file
   - Enter your target job/career goal
   - Click "Analyze"
   - View AI-powered analysis results

4. **View History**:
   - Click on "History" to see all previous analyses
   - Track your progress and improvements

5. **Logout**:
   - Click "Logout" to end your session

## API Endpoints

- `GET/POST /` - Landing page
- `GET/POST /signup` - User registration
- `GET/POST /login` - User authentication
- `GET/POST /dashboard` - Resume analysis interface
- `GET /history` - View analysis history
- `GET /logout` - Logout user

## Database Models

### User
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password`: User password

### Report
- `id`: Primary key
- `user_id`: Foreign key to User
- `resume_text`: Uploaded/pasted resume content
- `result`: JSON string containing analysis results

## Features Breakdown

### Skills Assessment
Extracts and validates skills from the resume based on the target role

### Missing Skills Identification
Identifies gaps between current skills and those required for the target position

### Career Roadmap
Generates a prioritized learning path with estimated timelines for skill acquisition

### Interview Questions
Provides targeted interview questions based on the resume and target role

## Mock Data

When OpenAI API key is not configured, the application returns realistic mock data:
- Sample skills: Python, Data Analysis, Problem Solving
- Missing skills: Machine Learning, Advanced SQL, Cloud Computing
- Career roadmap with 4 key milestones
- 4 relevant interview questions

## Requirements

See `requirements.txt` for complete list:
- flask
- sqlalchemy
- PyPDF2
- python-docx
- openai
- waitress

## Future Enhancements

- Integration with more AI models
- Resume formatting suggestions
- Salary prediction based on skills
- LinkedIn integration
- Job recommendation system
- Skill proficiency level tracking
- Performance analytics dashboard

## Notes

- Database file is automatically created on first run
- File uploads are temporarily processed and not permanently stored (unless saved to database)
- Mock AI responses are used when API key is not available
- All user data is stored locally in SQLite

## Contributing

Feel free to submit issues and enhancement requests!

## Author

Developed as part of Vocational Training program
