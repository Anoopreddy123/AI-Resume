# 🤖 Resume Builder AI - GUI Version

An interactive web application that lets you customize your resume in real-time using AI. Chat with the AI on the right side while seeing your resume PDF preview on the left.

## ✨ Features

- **💬 Interactive Chat Interface**: Send job descriptions and get instant resume updates
- **📄 Live PDF Preview**: See your resume update in real-time on the left side
- **🎯 Smart AI Analysis**: Automatically analyzes job descriptions and tech stacks
- **⚡ Real-time Updates**: No need to refresh - see changes instantly
- **📥 Download PDF**: Get your customized resume as a PDF file
- **🔧 Section Control**: Choose which sections to update (Experience, Skills, Summary, etc.)

## 🚀 Quick Start

### 1. Launch the GUI
```bash
python3 run_gui.py
```

### 2. Open in Browser
The app will automatically open in your browser at `http://localhost:8501`

### 3. Start Customizing
1. **Paste a job description** in the text area
2. **Select sections** you want to update
3. **Click "Update Resume"** and watch the magic happen!
4. **Download the PDF** when you're satisfied

## 🎯 How to Use

### Step 1: Load Your Resume
- The app automatically loads your `resume_template.tex`
- You'll see "Resume builder loaded successfully!" when ready

### Step 2: Send Job Description
- Paste the complete job description in the text area
- Include requirements, responsibilities, and preferred skills
- The AI will analyze the tech stack automatically

### Step 3: Select Sections
- **Experience**: Updates your work history to match the job
- **Skills**: Reorders and adds relevant technical skills
- **Summary**: Customizes your professional summary
- **Projects**: Highlights relevant projects
- **Education**: Emphasizes relevant coursework
- **Certifications**: Adds relevant certifications

### Step 4: Update and Review
- Click "🚀 Update Resume" to process
- Watch the PDF update in real-time on the left
- Use the chat to ask questions or make requests

### Step 5: Download
- Click "📥 Download PDF" to save your customized resume
- Use it for your job application!

## 💡 Tips for Best Results

1. **Complete Job Descriptions**: Paste the full job posting, not just a summary
2. **Include Tech Stack**: Make sure the job description mentions specific technologies
3. **Select Multiple Sections**: Update Experience, Skills, and Summary together for best results
4. **Review Changes**: Always review the AI-generated content before using
5. **Iterate**: Try different combinations of sections for different job types

## 🔧 Technical Requirements

- Python 3.8+
- LaTeX (for PDF generation) - Optional but recommended
- Internet connection (for Gemini AI API)

## 📁 File Structure

```
ResumeAI/
├── resume_gui.py          # Main GUI application
├── run_gui.py            # Launcher script
├── resume_builder.py     # Core resume building logic
├── resume_template.tex   # Your LaTeX resume template
├── api_config.py         # API configuration
└── output/               # Generated PDFs
```

## 🎨 Interface Layout

```
┌─────────────────────────────────────────────────────────┐
│                    Resume Builder AI                    │
├─────────────────────┬───────────────────────────────────┤
│   📄 Resume Preview │        💬 Chat Interface         │
│                     │                                   │
│   [PDF Preview]     │   Job Description:               │
│                     │   ┌─────────────────────────────┐ │
│   [Download PDF]    │   │ Paste job description here │ │
│                     │   └─────────────────────────────┘ │
│                     │                                   │
│                     │   Sections to Update:            │
│                     │   ☑ Experience  ☑ Skills        │
│                     │   ☑ Summary     ☐ Projects      │
│                     │                                   │
│                     │   [🚀 Update Resume]             │
│                     │                                   │
│                     │   Chat History:                  │
│                     │   You: Update my resume...       │
│                     │   AI: ✅ Successfully updated... │
└─────────────────────┴───────────────────────────────────┘
```

## 🚨 Troubleshooting

### LaTeX Not Installed
- **macOS**: `brew install --cask mactex`
- **Ubuntu/Debian**: `sudo apt-get install texlive-full`
- **Windows**: Download from https://miktex.org/

### API Key Issues
- Make sure your API key is set in `api_config.py`
- Get your key from: https://makersuite.google.com/app/apikey

### App Won't Start
- Run `python3 run_gui.py` from the ResumeAI directory
- Check that all dependencies are installed: `pip install -r requirements.txt`

## 🎉 Enjoy Building Your Perfect Resume!

The AI will help you create targeted resumes for each job application, saving you hours of manual customization!
