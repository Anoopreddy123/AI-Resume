#!/usr/bin/env python3
"""
Example usage of the Resume Builder
"""

import os
from resume_builder import ResumeBuilder
from config import validate_config, get_output_path

def example_basic_usage():
    """Basic example of updating a single section"""
    print("=== Basic Usage Example ===")
    
    # Initialize the resume builder (will use api_config.py)
    builder = ResumeBuilder()
    builder.extract_sections()
    
    # Example job description
    job_description = """
    We are seeking a Senior Python Developer with expertise in machine learning and cloud technologies.
    The ideal candidate should have:
    - 5+ years of Python development experience
    - Strong background in machine learning and data science
    - Experience with AWS, Docker, and Kubernetes
    - Leadership experience and team mentoring skills
    - Experience with microservices architecture
    """
    
    # Update the experience section
    print("Updating experience section...")
    builder.update_section('experience', job_description)
    
    # Save the updated resume
    output_path = get_output_path("resume_updated_experience.tex")
    builder.save_resume(output_path)
    print(f"Updated resume saved to: {output_path}")

def example_multiple_sections():
    """Example of updating multiple sections"""
    print("\n=== Multiple Sections Example ===")
    
    builder = ResumeBuilder()
    builder.extract_sections()
    
    # Different job description for a data science role
    job_description = """
    Data Scientist Position:
    We need a Data Scientist with strong Python skills and machine learning expertise.
    Requirements:
    - PhD or Master's in Computer Science, Statistics, or related field
    - 3+ years of experience in data science and machine learning
    - Proficiency in Python, R, SQL, and statistical analysis
    - Experience with deep learning frameworks (TensorFlow, PyTorch)
    - Strong communication skills for presenting findings to stakeholders
    - Experience with big data tools (Spark, Hadoop)
    """
    
    # Update multiple sections
    sections_to_update = ['summary', 'skills', 'projects', 'education']
    builder.update_multiple_sections(sections_to_update, job_description)
    
    # Save the updated resume
    output_path = get_output_path("resume_data_scientist.tex")
    builder.save_resume(output_path)
    print(f"Data scientist resume saved to: {output_path}")

def example_interactive_mode():
    """Interactive mode for custom updates"""
    print("\n=== Interactive Mode ===")
    
    builder = ResumeBuilder()
    builder.extract_sections()
    
    print("Available sections:", builder.get_available_sections())
    
    # Get user input
    job_description = input("\nEnter the job description: ")
    
    print("\nWhich sections would you like to update? (comma-separated)")
    print("Available: summary, experience, education, skills, projects, certifications, languages")
    sections_input = input("Sections: ")
    
    sections = [s.strip() for s in sections_input.split(',')]
    
    # Update selected sections
    builder.update_multiple_sections(sections, job_description)
    
    # Save with custom filename
    filename = input("\nEnter output filename (e.g., my_resume.tex): ")
    output_path = get_output_path(filename)
    builder.save_resume(output_path)
    print(f"Resume saved to: {output_path}")

def example_preview_sections():
    """Example of previewing section content"""
    print("\n=== Preview Sections Example ===")
    
    builder = ResumeBuilder()
    builder.extract_sections()
    
    # Preview all sections
    for section_name in builder.get_available_sections():
        print(f"\n--- {section_name.upper()} SECTION ---")
        content = builder.preview_section(section_name)
        print(content[:200] + "..." if len(content) > 200 else content)

def main():
    """Main function to run examples"""
    print("Resume Builder - Example Usage")
    print("=" * 40)
    
    # Validate configuration
    try:
        validate_config()
        print("✅ Configuration validated successfully")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\nPlease make sure to:")
        print("1. Set your GEMINI_API_KEY environment variable")
        print("2. Have resume_template.tex in the current directory")
        return
    
    # Run examples
    try:
        # Uncomment the examples you want to run
        
        # example_basic_usage()
        # example_multiple_sections()
        # example_interactive_mode()
        # example_preview_sections()
        
        print("\nTo run examples, uncomment the desired function calls in main()")
        print("Make sure to add your API key to api_config.py first!")
        
    except Exception as e:
        print(f"❌ Error running examples: {e}")

if __name__ == "__main__":
    main()
