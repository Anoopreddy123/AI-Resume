#!/usr/bin/env python3
"""
Interactive Resume Builder
Run this to interactively update your resume
"""

from resume_builder import ResumeBuilder

def interactive_resume_builder():
    """Interactive resume builder"""
    
    print("🎯 Interactive Resume Builder")
    print("=" * 40)
    
    # Initialize the resume builder
    builder = ResumeBuilder()
    builder.extract_sections()
    
    print(f"📋 Available sections: {', '.join(builder.get_available_sections())}")
    print()
    
    # Get job description from user
    print("📝 Enter the job description:")
    print("(Paste the full job description and press Enter twice when done)")
    print("-" * 40)
    
    job_description_lines = []
    while True:
        line = input()
        if line == "" and len(job_description_lines) > 0:
            break
        job_description_lines.append(line)
    
    job_description = "\n".join(job_description_lines)
    
    if not job_description.strip():
        print("❌ No job description provided. Exiting.")
        return
    
    print("\n🔍 Job description received!")
    print(f"Length: {len(job_description)} characters")
    print()
    
    # Ask which sections to update
    print("Which sections would you like to update?")
    print("Available: experience, skills, summary, projects, education, certifications")
    print("Enter section names separated by commas (e.g., experience,skills,summary):")
    
    sections_input = input("Sections: ").strip()
    
    if not sections_input:
        print("❌ No sections specified. Exiting.")
        return
    
    sections = [s.strip() for s in sections_input.split(',')]
    
    # Validate sections
    available_sections = builder.get_available_sections()
    valid_sections = [s for s in sections if s in available_sections]
    invalid_sections = [s for s in sections if s not in available_sections]
    
    if invalid_sections:
        print(f"⚠️  Invalid sections: {', '.join(invalid_sections)}")
        print(f"Valid sections: {', '.join(available_sections)}")
    
    if not valid_sections:
        print("❌ No valid sections to update. Exiting.")
        return
    
    print(f"\n🔄 Updating sections: {', '.join(valid_sections)}")
    print("-" * 40)
    
    # Update sections
    for section in valid_sections:
        print(f"🔄 Updating {section} section...")
        success = builder.update_section(section, job_description)
        if success:
            print(f"✅ {section.capitalize()} section updated!")
        else:
            print(f"❌ Failed to update {section} section")
        print()
    
    # Ask for output filename
    output_filename = input("Enter output filename (e.g., my_updated_resume.tex): ").strip()
    if not output_filename:
        output_filename = "updated_resume.tex"
    
    if not output_filename.endswith('.tex'):
        output_filename += '.tex'
    
    # Save the updated resume
    output_path = f"output/{output_filename}"
    builder.save_resume(output_path)
    
    print(f"\n🎉 Resume updated successfully!")
    print(f"📁 Saved to: {output_path}")
    print("\nNext steps:")
    print("1. Compile the LaTeX file to PDF")
    print("2. Review the updated content")
    print("3. Make any final adjustments if needed")

if __name__ == "__main__":
    interactive_resume_builder()
