#!/usr/bin/env python3
"""
Resume Builder using Gemini API
Automatically updates resume sections based on job descriptions
"""

import os
import json
import re
from typing import Dict, List, Optional
from dataclasses import dataclass
import google.generativeai as genai
from pathlib import Path

# Try to import from api_config, fallback to environment variable
try:
    from api_config import GEMINI_API_KEY
except ImportError:
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

@dataclass
class ResumeSection:
    """Represents a section of the resume"""
    name: str
    content: str
    start_marker: str
    end_marker: str

class ResumeBuilder:
    def __init__(self, api_key: str = None, resume_template_path: str = None):
        """
        Initialize the Resume Builder
        
        Args:
            api_key: Gemini API key (optional, will use api_config.py or env var)
            resume_template_path: Path to the LaTeX resume template (optional)
        """
        # Use provided API key or fallback to global config
        self.api_key = api_key or GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("API key not found. Please set GEMINI_API_KEY in api_config.py or as environment variable")
        
        # Use provided template path or fallback to default
        self.resume_template_path = resume_template_path or "resume_template.tex"
        self.resume_content = ""
        self.sections = {}
        
        # Configure Gemini API
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Load resume template
        self.load_resume_template()
        
    def load_resume_template(self):
        """Load the LaTeX resume template"""
        try:
            with open(self.resume_template_path, 'r', encoding='utf-8') as file:
                self.resume_content = file.read()
            print(f"✅ Loaded resume template from {self.resume_template_path}")
        except FileNotFoundError:
            print(f"❌ Resume template not found at {self.resume_template_path}")
            raise
    
    def extract_sections(self):
        """Extract sections from the LaTeX template using markers"""
        # Define section markers - these should be in your LaTeX template
        section_markers = {
            'experience': ('% BEGIN_EXPERIENCE', '% END_EXPERIENCE'),
            'education': ('% BEGIN_EDUCATION', '% END_EDUCATION'),
            'skills': ('% BEGIN_SKILLS', '% END_SKILLS'),
            'projects': ('% BEGIN_PROJECTS', '% END_PROJECTS'),
            'summary': ('% BEGIN_SUMMARY', '% END_SUMMARY')
        }
        
        for section_name, (start_marker, end_marker) in section_markers.items():
            start_pos = self.resume_content.find(start_marker)
            end_pos = self.resume_content.find(end_marker)
            
            if start_pos != -1 and end_pos != -1:
                # Extract content between markers
                start_pos += len(start_marker)
                content = self.resume_content[start_pos:end_pos].strip()
                
                self.sections[section_name] = ResumeSection(
                    name=section_name,
                    content=content,
                    start_marker=start_marker,
                    end_marker=end_marker
                )
                print(f"✅ Extracted section: {section_name}")
            else:
                print(f"⚠️  Section markers not found for: {section_name}")
    
    def generate_section_content(self, section_name: str, job_description: str, 
                               current_content: str = "") -> str:
        """
        Generate updated content for a specific section using Gemini API
        
        Args:
            section_name: Name of the section to update
            job_description: Job description to tailor content to
            current_content: Current content of the section
            
        Returns:
            Updated section content
        """
        # Enhanced prompt with F-1 OPT considerations and ATS optimization
        base_prompt = """
        You are an expert resume reviewer and career coach specializing in software engineering roles, 
        particularly for F-1 OPT students seeking employment in the US tech industry. You understand 
        both technical requirements and ATS optimization needs.
        
        Key Guidelines:
        - Analyze the job description's tech stack and prioritize matching technologies
        - Lead with quantifiable impact and business value
        - Use strong action verbs (Architected, Implemented, Optimized, Led)
        - Emphasize technologies mentioned in the job description
        - Show leadership and collaboration skills
        - Address F-1 OPT status appropriately
        - Use ATS-friendly keywords and formatting
        - Maintain LaTeX formatting intact
        """
        
        prompts = {
            'experience': f"""
            {base_prompt}
            
            Update the experience section of my resume to better match this job description:
            
            Job Description:
            {job_description}
            
            Current Experience Section:
            {current_content}
            
            Please rewrite the experience section to:
            1. FIRST: Extract and prioritize the tech stack from the job description
            2. Lead each bullet with quantifiable results and business impact
            3. Use strong action verbs and emphasize technologies from the job description
            4. Highlight experiences that directly match the required tech stack
            5. Include ATS-friendly keywords from the job description
            6. Show progression and growth in responsibilities
            7. Address F-1 OPT considerations (US education, work authorization)
            8. Keep the LaTeX formatting intact
            9. Make it compelling for both technical and non-technical recruiters
            
            Return only the updated LaTeX content for the experience section.
            """,
            
            'skills': f"""
            {base_prompt}
            
            Update the skills section of my resume to better match this job description:
            
            Job Description:
            {job_description}
            
            Current Skills Section:
            {current_content}
            
            Please rewrite the skills section to:
            1. FIRST: Extract the complete tech stack from the job description
            2. Prioritize and lead with technologies mentioned in the job description
            3. Use industry-standard terminology and ATS-friendly keywords
            4. Organize skills by relevance to the job requirements
            5. Include both technical and soft skills
            6. Add any missing technologies from the job description
            7. Show balance between breadth and depth
            8. Keep the LaTeX formatting intact
            
            Return only the updated LaTeX content for the skills section.
            """,
            
            'summary': f"""
            {base_prompt}
            
            Update the professional summary section of my resume to better match this job description:
            
            Job Description:
            {job_description}
            
            Current Summary Section:
            {current_content}
            
            Please rewrite the summary to:
            1. FIRST: Extract key technologies from the job description
            2. Lead with years of experience and technologies from the job description
            3. Highlight specialization that matches the job requirements
            4. Include quantifiable achievements and business impact
            5. Address F-1 OPT status ("US-educated" or "Authorized to work in the US")
            6. Use ATS-friendly keywords from the job description
            7. Keep it concise (2-3 sentences) but impactful
            8. Make it compelling for both technical and non-technical recruiters
            9. Keep the LaTeX formatting intact
            
            Return only the updated LaTeX content for the summary section.
            """,
            
            'projects': f"""
            {base_prompt}
            
            Update the projects section of my resume to better match this job description:
            
            Job Description:
            {job_description}
            
            Current Projects Section:
            {current_content}
            
            Please rewrite the projects section to:
            1. FIRST: Extract technologies from the job description
            2. Lead with technical complexity and business impact
            3. Emphasize projects using technologies from the job description
            4. Include specific technologies and architecture patterns
            5. Show full-stack capabilities and modern practices (CI/CD, containerization)
            6. Highlight innovation (AI/ML integration, real-time processing)
            7. Include quantifiable metrics (users served, performance improvements)
            8. Demonstrate problem-solving and technical leadership
            9. Keep the LaTeX formatting intact
            
            Return only the updated LaTeX content for the projects section.
            """,
            
            'education': f"""
            Update the education section of my resume to better match this job description:
            
            Job Description:
            {job_description}
            
            Current Education Section:
            {current_content}
            
            Please rewrite the education section to:
            1. Emphasize relevant coursework or specializations
            2. Highlight academic achievements relevant to the role
            3. Keep the LaTeX formatting intact
            
            Return only the updated LaTeX content for the education section.
            """
        }
        
        if section_name not in prompts:
            raise ValueError(f"Unknown section: {section_name}")
        
        try:
            response = self.model.generate_content(prompts[section_name])
            return response.text.strip()
        except Exception as e:
            print(f"❌ Error generating content for {section_name}: {str(e)}")
            return current_content
    
    def update_section(self, section_name: str, job_description: str):
        """
        Update a specific section of the resume
        
        Args:
            section_name: Name of the section to update
            job_description: Job description to tailor content to
        """
        if section_name not in self.sections:
            print(f"❌ Section '{section_name}' not found in resume template")
            return False
        
        print(f"🔄 Updating {section_name} section...")
        
        # Generate new content
        new_content = self.generate_section_content(
            section_name, 
            job_description, 
            self.sections[section_name].content
        )
        
        # Update the section
        self.sections[section_name].content = new_content
        
        # Update the main resume content
        start_marker = self.sections[section_name].start_marker
        end_marker = self.sections[section_name].end_marker
        
        start_pos = self.resume_content.find(start_marker)
        end_pos = self.resume_content.find(end_marker)
        
        if start_pos != -1 and end_pos != -1:
            start_pos += len(start_marker)
            self.resume_content = (
                self.resume_content[:start_pos] + 
                '\n' + new_content + '\n' + 
                self.resume_content[end_pos:]
            )
            print(f"✅ Successfully updated {section_name} section")
            return True
        else:
            print(f"❌ Could not find section markers for {section_name}")
            return False
    
    def save_resume(self, output_path: str):
        """Save the updated resume to a file"""
        try:
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write(self.resume_content)
            print(f"✅ Resume saved to {output_path}")
        except Exception as e:
            print(f"❌ Error saving resume: {str(e)}")
    
    def update_multiple_sections(self, sections: List[str], job_description: str):
        """
        Update multiple sections at once
        
        Args:
            sections: List of section names to update
            job_description: Job description to tailor content to
        """
        print(f"🔄 Updating {len(sections)} sections...")
        
        for section in sections:
            if section in self.sections:
                self.update_section(section, job_description)
            else:
                print(f"⚠️  Section '{section}' not found, skipping...")
    
    def get_available_sections(self) -> List[str]:
        """Get list of available sections in the resume"""
        return list(self.sections.keys())
    
    def preview_section(self, section_name: str) -> str:
        """Preview the current content of a section"""
        if section_name in self.sections:
            return self.sections[section_name].content
        else:
            return f"Section '{section_name}' not found"

def main():
    """Main function to demonstrate usage"""
    try:
        # Initialize resume builder (will use api_config.py or environment variable)
        builder = ResumeBuilder()
        builder.extract_sections()
        
        # Example job description
        job_description = """
        We are looking for a Senior Software Engineer with 5+ years of experience in Python, 
        machine learning, and cloud technologies. The ideal candidate should have experience 
        with AWS, Docker, and have worked on large-scale data processing systems. 
        Strong communication skills and experience leading technical teams is preferred.
        """
        
        print("\n📋 Available sections:", builder.get_available_sections())
        
        # Update specific sections
        sections_to_update = ['experience', 'skills', 'summary']
        builder.update_multiple_sections(sections_to_update, job_description)
        
        # Save updated resume
        output_path = "output/updated_resume.tex"
        builder.save_resume(output_path)
        
        print(f"\n🎉 Resume updated successfully! Check {output_path}")
        
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\nPlease:")
        print("1. Edit api_config.py and add your Gemini API key")
        print("2. Or set GEMINI_API_KEY environment variable")
        print("3. Get your API key from: https://makersuite.google.com/app/apikey")

if __name__ == "__main__":
    main()
