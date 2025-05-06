
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
from resume_parser import parse_resume
from gemini_api import get_resume_feedback

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'resume' not in request.files:
        return jsonify({'error': 'No resume file uploaded'})

    file = request.files['resume']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Extract resume text
    resume_text = parse_resume(filepath)

    # Optional: get job description
    job_desc = request.form.get('job_description', '')

    # Call Gemini AI
    feedback = get_resume_feedback(resume_text, job_desc)

    return jsonify({'feedback': feedback})

if __name__ == '__main__':
    app.run(debug=True)
