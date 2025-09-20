#!/usr/bin/env python3
"""
My Resume Update Script
Customize this for your specific job applications
"""

from resume_builder import ResumeBuilder

def update_resume_for_job():
    """Update resume for a specific job"""
    
    # Initialize the resume builder
    builder = ResumeBuilder()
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
    
    # Save the updated resume
    output_filename = "senior_software_engineer_resume.tex"
    builder.save_resume(f"output/{output_filename}")
    
    print(f"🎉 Resume updated successfully!")
    print(f"📁 Saved to: output/{output_filename}")
    print("\nNext steps:")
    print("1. Compile the LaTeX file to PDF")
    print("2. Review the updated content")
    print("3. Make any final adjustments if needed")

if __name__ == "__main__":
    update_resume_for_job()
