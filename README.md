# Aptitude Test System

A comprehensive online assessment platform that evaluates candidates through multiple rounds including aptitude tests, coding challenges, and behavioral assessments.

## 🚀 Features

### 1. **Aptitude Test Round**
- Multiple choice questions with time limits
- Real-time timer and progress tracking
- Tab switching detection for security
- Automatic scoring and evaluation

### 2. **Coding Round**
- Multiple programming problems
- Support for Python, Java, C++, and JavaScript
- Real-time code execution using Judge0 API
- Test case validation and scoring
- Navigation between questions

### 3. **Behavioral Assessment**
- Mix of MCQ and written response questions
- AI-powered analysis of responses
- Progress tracking and timer
- Comprehensive evaluation system

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Code Execution**: Judge0 API
- **Security**: Tab switching detection, camera monitoring

## 📁 Project Structure

```
aptitude-test-system/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # Database models
│   ├── behavioral_analyzer.py # AI analysis module
│   ├── questions.json         # Aptitude questions
│   ├── coding_questions.json  # Coding problems
│   ├── behavioral_questions.json # Behavioral questions
│   └── video_storage/         # Video recordings
├── frontend/
│   ├── index.html             # Registration page
│   ├── candidate_form.html    # Candidate details form
│   ├── aptitude_test.html     # Aptitude test interface
│   ├── coding_questions.html  # Coding round interface
│   ├── behavioral_assessment.html # Behavioral assessment
│   ├── style.css              # Main stylesheet
│   └── script.js              # Main JavaScript
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- SQLAlchemy

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/gururajbkashyap/aptitude-test-system.git
   cd aptitude-test-system
   ```

2. **Install dependencies**
   ```bash
   pip install flask flask-sqlalchemy flask-cors
   ```

3. **Run the application**
   ```bash
   cd backend
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to `http://localhost:8000`

## 📋 Usage

### For Candidates
1. **Register**: Enter email and password
2. **Fill Details**: Provide personal information and skills
3. **Aptitude Test**: Complete 3 timed aptitude questions
4. **Coding Round**: Solve 3 programming problems
5. **Behavioral Assessment**: Answer behavioral questions
6. **View Results**: See your scores and analysis

### For Administrators
- Monitor candidate progress
- View detailed analytics
- Access video recordings (if enabled)
- Export results

## 🔒 Security Features

- **Tab Switching Detection**: Monitors and warns about tab switching
- **Camera Monitoring**: Optional video recording during tests
- **Time Limits**: Enforced time constraints for each section
- **Session Management**: Secure candidate session handling

## 📊 Assessment Components

### Aptitude Questions
- Logical reasoning
- Mathematical problems
- Pattern recognition
- Critical thinking

### Coding Problems
- Algorithm implementation
- Data structure manipulation
- Problem-solving skills
- Code quality assessment

### Behavioral Questions
- Communication skills
- Leadership qualities
- Problem-solving approach
- Team collaboration

## 🤖 AI Integration

The system includes AI-powered behavioral analysis that evaluates:
- Response quality and depth
- Communication skills
- Problem-solving approach
- Leadership indicators

## 📈 Scoring System

- **Aptitude Test**: Percentage based on correct answers
- **Coding Round**: Test case pass rate
- **Behavioral Assessment**: AI-analyzed response quality

## 🔧 Configuration

### Environment Variables
- `FLASK_ENV`: Development/Production mode
- `DATABASE_URL`: Database connection string
- `JUDGE0_API_KEY`: Judge0 API key for code execution

### API Keys Required
- Judge0 API key for code execution
- (Optional) AI service keys for behavioral analysis

## 📝 API Endpoints

- `POST /register` - Candidate registration
- `POST /details/<id>` - Save candidate details
- `GET /get_questions` - Fetch aptitude questions
- `POST /submit_aptitude/<id>` - Submit aptitude answers
- `GET /get_coding_questions` - Fetch coding problems
- `POST /submit_coding/<id>` - Submit coding solutions
- `GET /get_behavioral_questions` - Fetch behavioral questions
- `POST /submit_behavioral/<id>` - Submit behavioral responses

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set up a production WSGI server (Gunicorn)
2. Configure reverse proxy (Nginx)
3. Set up SSL certificates
4. Configure environment variables

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Gururaj B Kashyap**
- GitHub: [@gururajbkashyap](https://github.com/gururajbkashyap)
- Profile: An enthusiastic coder and fast learner who always wants to try something new and unique

## 🙏 Acknowledgments

- Judge0 API for code execution
- Flask community for excellent documentation
- All contributors and testers

---

⭐ Star this repository if you found it helpful!