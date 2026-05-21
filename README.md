# 📄 Smart Resume Analyser

A web application that analyzes resumes against job descriptions using **Google Gemini 1.5 Flash AI**. Upload your resume, paste a job description, and get instant AI-powered feedback on strengths, weaknesses, missing keywords, and improvement tips.

---

## ✨ Features

- **Multi-format support** — Upload resumes as PDF, DOCX, TXT, PNG, JPG, or JPEG
- **AI-powered analysis** — Powered by Google Gemini 1.5 Flash for intelligent feedback
- **Job description matching** — Compare your resume against a specific job posting
- **Structured feedback** — Get bullet-pointed insights on strengths, weaknesses, missing keywords, and tips
- **Clean UI** — Responsive interface built with Tailwind CSS

---

## 🛠️ Tech Stack

| Layer      | Technology                        |
|------------|-----------------------------------|
| Backend    | Python, Flask                     |
| AI Model   | Google Gemini 1.5 Flash           |
| Parsing    | pdfminer.six, docx2txt, pytesseract, Pillow |
| Frontend   | HTML, Tailwind CSS, Vanilla JS    |

---

## 📁 Project Structure

```
smart_resume_analyser1/
├── app.py               # Flask app — routes and file upload logic
├── gemini_api.py        # Gemini AI integration and prompt engineering
├── resume_parser.py     # Resume text extraction (PDF, DOCX, image, TXT)
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Main UI page
├── static/
│   └── css/
│       └── style.css    # Glow animation styles
└── uploads/             # Temporary storage for uploaded resumes
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)
- Tesseract OCR installed (required for image-based resumes)
  - Windows: [Download installer](https://github.com/UB-Mannheim/tesseract/wiki)
  - macOS: `brew install tesseract`
  - Linux: `sudo apt install tesseract-ocr`

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/smart-resume-analyser.git
   cd smart-resume-analyser/smart_resume_analyser1
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set your Gemini API key**

   Open `gemini_api.py` and replace the placeholder with your actual key:

   ```python
   genai.configure(api_key="YOUR_GEMINI_API_KEY")
   ```

5. **Run the app**

   ```bash
   python app.py
   ```

6. **Open in browser**

   Navigate to `http://127.0.0.1:5000`

---

## 🖥️ Usage

1. Click **Choose File** and upload your resume (PDF, DOCX, TXT, or image)
2. Optionally paste a **job description** in the text area
3. Click **Analyze Resume**
4. Wait for the glowing animation — your AI feedback will appear below

---

## 📦 Dependencies

```
Flask
pdfminer.six
docx2txt
pytesseract
Pillow
google-generativeai
```

Install all at once with:

```bash
pip install -r requirements.txt
```

---

## ⚠️ Notes

- Keep your Gemini API key private — avoid committing it to version control. Consider using environment variables or a `.env` file.
- Uploaded files are stored temporarily in the `uploads/` folder and are not automatically deleted.
- OCR accuracy for image-based resumes depends on image quality and Tesseract installation.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
