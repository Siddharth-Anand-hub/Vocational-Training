from flask  import Flask ,render_template, request ,redirect ,session # type: ignore[import]
from db import Base , engine , SessionLocal
import models
import PyPDF2
import docx
import json

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Create database tables
Base.metadata.create_all(engine)

#home
@app.route('/')
def home():
    if 'user' in session:
        return redirect('/dashboard')
    return render_template('landing.html')

#----signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    db = SessionLocal()
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        existing_user = db.query(models.User).filter_by(email=email).first()
        if existing_user:
            return "User with this email already exists!"
        
        user = models.User(username=username, email=email, password=password)
        db.add(user)
        db.commit()

        return redirect('/login')
    
    return render_template('signup.html')

# ---login
@app.route('/login', methods=['GET', 'POST'])
def login():
    db = SessionLocal()
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = db.query(models.User).filter_by(email=email, password=password).first()
        if user:
            session['user'] = user.id
            return redirect('/dashboard')
        else:
            return "Invalid email or password!"

    return render_template('login.html')

#---dashboard
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    
    db = SessionLocal()
    user = db.query(models.User).filter_by(id=session['user']).first()
    if not user:
        return redirect('/login')
    
    result = None

    if request.method == 'POST':
        user_goal = request.form.get('goal')
        resume_text = request.form.get('resume')

        file = request.files.get('file')


#file handling
        if file and file.filename:
            if file.filename.endswith('.pdf'):
                try:
                    pdf_reader = PyPDF2.PdfReader(file)
                    text = ""
                    for page in pdf_reader.pages:
                        text += page.extract_text()
                    resume_text = text    
                except Exception as e:
                    result = {"error": f"Error reading PDF file: {e}"}
            elif file.filename.endswith('.docx'):
                try:
                    doc = docx.Document(file)
                    text = ""
                    for para in doc.paragraphs:
                        text += para.text + "\n"
                    resume_text = text
                except Exception as e:
                    result = {"error": f"Error reading DOCX file: {e}"}
        if resume_text and user_goal:
            try:
                from ai import analyze_resume  
                result = analyze_resume(resume_text, user_goal)    
           # save the result to the database
                db = SessionLocal()
                user = db.query(models.User).filter_by(id=session['user']).first()

                report = models.Report(
                    user_id=user.id,
                    resume_text=resume_text,
                    result=json.dumps(result)
                )
                db.add(report)
                db.commit()
            except Exception as e:
                result = {"error": f"Error analyzing resume: {e}"}

        return render_template(
            "dashboard.html",
            user=user.username,
            result=result
        )  
    
    # GET request - show dashboard without any result
    return render_template(
        "dashboard.html",
        user=user.username,
        result=None
    )


#history
@app.route('/history')
def history():
    if 'user' not in session:
        return redirect('/login')
    db = SessionLocal()
    user = db.query(models.User).filter_by(id=session['user']).first()
    reports = db.query(models.Report).filter_by(user_id=user.id).all()
    # convert json string > to dict            
    parsed_reports = []
    for r in reports:
        try:
            parsed_result = json.loads(r.result)
        except Exception:
            parsed_result = []

        parsed_reports.append({
            "resume": r.resume_text,
            "result": parsed_result
        })

    return render_template(
        "history.html",
        reports=parsed_reports
    )
#logout route
@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect("/login")

if __name__ == '__main__':
    from waitress import serve
    serve(app, host='0.0.0.0', port=5000)

 