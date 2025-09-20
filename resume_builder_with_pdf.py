#!/usr/bin/env python3
"""
Resume Builder with PDF Compilation
Automatically updates resume and compiles to PDF
"""

from resume_builder import ResumeBuilder
import subprocess
import os
from pathlib import Path

class ResumeBuilderWithPDF(ResumeBuilder):
    """Extended ResumeBuilder that automatically compiles to PDF"""
    
    def __init__(self, api_key=None, resume_template_path=None):
        super().__init__(api_key, resume_template_path)
        self.pdf_compiled = False
    
    def check_latex_installation(self):
        """Check if LaTeX is installed"""
        try:
            result = subprocess.run(['pdflatex', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def compile_to_pdf(self, tex_file_path, output_dir="output"):
        """Compile LaTeX file to PDF"""
        if not self.check_latex_installation():
            print("❌ LaTeX (pdflatex) not installed. Cannot compile to PDF.")
            print("Install LaTeX:")
            print("• macOS: brew install --cask mactex")
            print("• Ubuntu/Debian: sudo apt-get install texlive-full")
            return False
        
        tex_file = Path(tex_file_path)
        if not tex_file.exists():
            print(f"❌ LaTeX file not found: {tex_file_path}")
            return False
        
        # Create output directory
        Path(output_dir).mkdir(exist_ok=True)
        
        base_name = tex_file.stem
        pdf_name = f"{base_name}.pdf"
        
        print(f"🔄 Compiling {tex_file.name} to PDF...")
        
        try:
            tex_dir = tex_file.parent
            tex_filename = tex_file.name
            
            # Run pdflatex twice
            for pass_num in [1, 2]:
                result = subprocess.run([
                    'pdflatex',
                    '-interaction=nonstopmode',
                    '-output-directory', output_dir,
                    tex_filename
                ], cwd=tex_dir, capture_output=True, text=True, timeout=60)
                
                if result.returncode != 0:
                    print(f"❌ LaTeX compilation failed on pass {pass_num}")
                    return False
            
            # Check if PDF was created
            pdf_path = Path(output_dir) / pdf_name
            if pdf_path.exists():
                print(f"✅ PDF created: {pdf_path}")
                self.pdf_compiled = True
                return True
            else:
                print("❌ PDF file was not created")
                return False
                
        except Exception as e:
            print(f"❌ Error during compilation: {e}")
            return False
    
    def save_resume_with_pdf(self, output_path, compile_pdf=True):
        """Save resume and optionally compile to PDF"""
        # Save the LaTeX file
        self.save_resume(output_path)
        
        if compile_pdf:
            # Compile to PDF
            success = self.compile_to_pdf(output_path)
            if success:
                pdf_path = str(Path(output_path).with_suffix('.pdf'))
                print(f"📄 Resume ready: {pdf_path}")
            else:
                print("⚠️  LaTeX file saved, but PDF compilation failed")
        else:
            print(f"📄 LaTeX file saved: {output_path}")

def update_resume_for_job_with_pdf():
    """Update resume for a specific job and compile to PDF"""
    
    # Initialize the resume builder
    builder = ResumeBuilderWithPDF()
    builder.extract_sections()
    
    # Job description - Replace this with the actual job you're applying for
    job_description = """
    Senior Software Engineer - Tech Company
    
    We are looking for a Senior Software Engineer with:
    - 5+ years of experience in Java, Spring Boot
    - Microservices architecture experience
    - AWS cloud experience (EC2, S3, Lambda, RDS)
    - Docker, Kubernetes containerization
    - PostgreSQL, Redis databases
    - Kafka messaging, REST APIs
    - OAuth2, JWT security
    - CI/CD pipelines (Jenkins, GitHub Actions)
    - Team leadership experience
    - FinTech or financial services background preferred
    """
    
    print("🚀 Updating resume for Senior Software Engineer role...")
    print("=" * 60)
    
    # Update specific sections
    sections_to_update = ['experience', 'skills', 'summary']
    
    for section in sections_to_update:
        print(f"🔄 Updating {section} section...")
        builder.update_section(section, job_description)
        print(f"✅ {section.capitalize()} section updated!")
        print()
    
    # Save and compile to PDF
    output_filename = "senior_software_engineer_resume.tex"
    builder.save_resume_with_pdf(f"output/{output_filename}")
    
    print(f"\n🎉 Resume updated and compiled to PDF!")
    print(f"📁 Files saved in: output/")
    print("\nNext steps:")
    print("1. Open the PDF file to review")
    print("2. Make any final adjustments if needed")
    print("3. Use the PDF for your job application")

if __name__ == "__main__":
    update_resume_for_job_with_pdf()
