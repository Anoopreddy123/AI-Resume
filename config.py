"""
Configuration file for Resume Builder
"""

import os
from pathlib import Path

# API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# File Paths
RESUME_TEMPLATE_PATH = "resume_template.tex"
OUTPUT_DIRECTORY = "output"
DEFAULT_OUTPUT_NAME = "updated_resume.tex"

# Section Configuration
AVAILABLE_SECTIONS = [
    'summary',
    'experience', 
    'education',
    'skills',
    'projects',
    'certifications',
    'languages'
]

# Gemini API Settings
GEMINI_MODEL = 'gemini-pro'
MAX_RETRIES = 3
REQUEST_TIMEOUT = 30

# LaTeX Section Markers
SECTION_MARKERS = {
    'summary': ('% BEGIN_SUMMARY', '% END_SUMMARY'),
    'experience': ('% BEGIN_EXPERIENCE', '% END_EXPERIENCE'),
    'education': ('% BEGIN_EDUCATION', '% END_EDUCATION'),
    'skills': ('% BEGIN_SKILLS', '% END_SKILLS'),
    'projects': ('% BEGIN_PROJECTS', '% END_PROJECTS'),
    'certifications': ('% BEGIN_CERTIFICATIONS', '% END_CERTIFICATIONS'),
    'languages': ('% BEGIN_LANGUAGES', '% END_LANGUAGES')
}

# Validation
def validate_config():
    """Validate configuration settings"""
    errors = []
    
    if not GEMINI_API_KEY:
        errors.append("GEMINI_API_KEY environment variable not set")
    
    if not Path(RESUME_TEMPLATE_PATH).exists():
        errors.append(f"Resume template not found at {RESUME_TEMPLATE_PATH}")
    
    # Create output directory if it doesn't exist
    Path(OUTPUT_DIRECTORY).mkdir(exist_ok=True)
    
    if errors:
        raise ValueError("Configuration errors:\n" + "\n".join(f"- {error}" for error in errors))
    
    return True

def get_output_path(filename: str = None) -> str:
    """Get the full output path for a file"""
    if filename is None:
        filename = DEFAULT_OUTPUT_NAME
    
    return str(Path(OUTPUT_DIRECTORY) / filename)
