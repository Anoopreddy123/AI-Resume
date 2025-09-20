# Resume Builder with Gemini AI

An intelligent resume builder that uses Google's Gemini API to automatically tailor your resume sections based on job descriptions. This tool helps you create customized resumes for different job applications by updating specific sections like experience, skills, summary, and more.

## Features

- 🤖 **AI-Powered Updates**: Uses Gemini API to intelligently update resume sections
- 📝 **LaTeX Support**: Works with LaTeX resume templates
- 🎯 **Section-Specific Updates**: Update individual sections or multiple sections at once
- 🔧 **Configurable**: Easy configuration through environment variables
- 📊 **Multiple Output Formats**: Save updated resumes with custom filenames
- 🔍 **Preview Mode**: Preview section content before updating

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Gemini API key**:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
   
   Or create a `.env` file:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Quick Start

### Basic Usage

```python
from resume_builder import ResumeBuilder

# Initialize the builder
builder = ResumeBuilder(api_key="your_api_key", resume_template_path="resume_template.tex")
builder.extract_sections()

# Update a specific section
job_description = "We are looking for a Python developer with ML experience..."
builder.update_section('experience', job_description)

# Save the updated resume
builder.save_resume("updated_resume.tex")
```

### Update Multiple Sections

```python
# Update multiple sections at once
sections_to_update = ['experience', 'skills', 'summary']
builder.update_multiple_sections(sections_to_update, job_description)
```

## LaTeX Template Setup

Your LaTeX resume template should include section markers for the AI to identify and update sections:

```latex
% BEGIN_EXPERIENCE
\section{Experience}
% Your experience content here
% END_EXPERIENCE

% BEGIN_SKILLS
\section{Technical Skills}
% Your skills content here
% END_SKILLS

% BEGIN_SUMMARY
\section{Professional Summary}
% Your summary content here
% END_SUMMARY
```

## Available Sections

The tool can update the following sections:

- **summary**: Professional summary/objective
- **experience**: Work experience
- **education**: Educational background
- **skills**: Technical skills
- **projects**: Notable projects
- **certifications**: Professional certifications
- **languages**: Language proficiencies

## Configuration

Edit `config.py` to customize:

- API settings
- File paths
- Section markers
- Output directory

## Examples

### Example 1: Update Experience Section

```python
from resume_builder import ResumeBuilder

builder = ResumeBuilder(api_key="your_key", resume_template_path="resume_template.tex")
builder.extract_sections()

job_description = """
Senior Python Developer position requiring:
- 5+ years Python experience
- Machine learning expertise
- AWS cloud experience
- Team leadership skills
"""

builder.update_section('experience', job_description)
builder.save_resume("python_dev_resume.tex")
```

### Example 2: Data Science Role

```python
# Update multiple sections for a data science role
sections = ['summary', 'skills', 'projects', 'education']
job_description = "Data Scientist role requiring ML, Python, R, and statistical analysis..."

builder.update_multiple_sections(sections, job_description)
builder.save_resume("data_scientist_resume.tex")
```

### Example 3: Interactive Mode

```python
from example_usage import example_interactive_mode
example_interactive_mode()
```

## File Structure

```
ResumeAI/
├── resume_builder.py      # Main resume builder class
├── config.py             # Configuration settings
├── resume_template.tex   # LaTeX resume template
├── example_usage.py      # Usage examples
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## API Key Setup

1. Get your Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Set it as an environment variable:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

## Usage Tips

1. **Job Description Quality**: Provide detailed, specific job descriptions for better results
2. **Section Selection**: Choose relevant sections based on the job requirements
3. **Review Output**: Always review the AI-generated content before using
4. **Template Markers**: Ensure your LaTeX template has proper section markers
5. **Backup**: Keep backups of your original resume template

## Troubleshooting

### Common Issues

1. **API Key Error**: Make sure your Gemini API key is set correctly
2. **Template Not Found**: Ensure `resume_template.tex` exists in the project directory
3. **Section Not Found**: Check that your LaTeX template has the required section markers
4. **Empty Output**: Verify your API key has sufficient quota and permissions

### Debug Mode

Enable debug output by modifying the code to print more information:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## License

This project is open source and available under the MIT License.
