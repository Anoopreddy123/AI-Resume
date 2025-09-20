#!/usr/bin/env python3
"""
Interactive Resume Builder GUI
Chat interface with PDF preview
"""

import streamlit as st
import os
import tempfile
import subprocess
from pathlib import Path
import base64
from resume_builder import ResumeBuilder
import time

# Page configuration
st.set_page_config(
    page_title="Resume Builder AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better layout
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        color: #1f77b4;
    }
    .chat-container {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .pdf-container {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #e9ecef;
        margin: 1rem 0;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 0.75rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.75rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def check_latex_installation():
    """Check if LaTeX is installed"""
    try:
        result = subprocess.run(['pdflatex', '--version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def compile_latex_to_pdf(tex_content, output_filename):
    """Compile LaTeX content to PDF"""
    try:
        # Create temporary directory
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_dir = Path(temp_dir)
            
            # Write LaTeX content to file
            tex_file = temp_dir / f"{output_filename}.tex"
            tex_file.write_text(tex_content, encoding='utf-8')
            
            # Compile to PDF
            result = subprocess.run([
                'pdflatex',
                '-interaction=nonstopmode',
                '-output-directory', str(temp_dir),
                str(tex_file)
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                pdf_file = temp_dir / f"{output_filename}.pdf"
                if pdf_file.exists():
                    return pdf_file.read_bytes()
            
            return None
    except Exception as e:
        st.error(f"LaTeX compilation error: {e}")
        return None

def display_pdf(pdf_bytes):
    """Display PDF in Streamlit"""
    if pdf_bytes:
        base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)
    else:
        st.error("Failed to generate PDF")

def display_latex_source(latex_content):
    """Display LaTeX source in a readable format"""
    if latex_content:
        st.markdown("### 📄 Your Customized Resume (LaTeX Source)")
        st.markdown("---")
        
        # Show a formatted version of the LaTeX
        st.code(latex_content, language="latex")
        
        # Add download button for LaTeX file
        st.download_button(
            label="📥 Download LaTeX File",
            data=latex_content,
            file_name="customized_resume.tex",
            mime="text/plain"
        )
        
        st.markdown("---")
        st.markdown("### 🌐 Compile to PDF Online")
        st.markdown("**Choose an online LaTeX compiler:**")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Overleaf** (Recommended)")
            st.markdown("[![Overleaf](https://img.shields.io/badge/Overleaf-47A141?style=for-the-badge&logo=Overleaf&logoColor=white)](https://www.overleaf.com/)")
            st.markdown("1. Download the .tex file above")
            st.markdown("2. Upload to Overleaf")
            st.markdown("3. Compile to PDF")
        
        with col2:
            st.markdown("**LaTeX Online**")
            st.markdown("[![LaTeX Online](https://img.shields.io/badge/LaTeX_Online-008080?style=for-the-badge&logo=latex&logoColor=white)](https://latexonline.cc/)")
            st.markdown("1. Copy the LaTeX code")
            st.markdown("2. Paste in LaTeX Online")
            st.markdown("3. Get instant PDF")
        
        with col3:
            st.markdown("**ShareLaTeX**")
            st.markdown("[![ShareLaTeX](https://img.shields.io/badge/ShareLaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)](https://www.sharelatex.com/)")
            st.markdown("1. Create new project")
            st.markdown("2. Upload .tex file")
            st.markdown("3. Compile to PDF")
        
        st.markdown("---")
        st.success("💡 **Pro Tip:** Overleaf is the most popular and user-friendly option!")
    else:
        st.info("Upload a job description to see your customized resume")

def initialize_session_state():
    """Initialize session state variables"""
    if 'resume_builder' not in st.session_state:
        st.session_state.resume_builder = None
    if 'current_pdf' not in st.session_state:
        st.session_state.current_pdf = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'current_resume_content' not in st.session_state:
        st.session_state.current_resume_content = ""

def load_resume_builder():
    """Load and initialize resume builder"""
    if st.session_state.resume_builder is None:
        try:
            with st.spinner("Loading resume builder..."):
                st.session_state.resume_builder = ResumeBuilder()
                st.session_state.resume_builder.extract_sections()
                st.session_state.current_resume_content = st.session_state.resume_builder.resume_content
            st.success("✅ Resume builder loaded successfully!")
        except Exception as e:
            st.error(f"❌ Error loading resume builder: {e}")
            return False
    return True

def main():
    """Main application"""
    
    # Initialize session state
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🤖 Resume Builder AI</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Check LaTeX installation
    latex_available = check_latex_installation()
    if not latex_available:
        st.warning("⚠️ LaTeX not installed. PDF preview will not be available. Install LaTeX for full functionality.")
    
    # Load resume builder
    if not load_resume_builder():
        st.stop()
    
    # Create two columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 📄 Resume Preview")
        st.markdown('<div class="pdf-container">', unsafe_allow_html=True)
        
        if st.session_state.current_resume_content:
            display_latex_source(st.session_state.current_resume_content)
        else:
            st.info("Upload a job description to see your customized resume")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # PDF download button
        if st.session_state.current_pdf:
            st.download_button(
                label="📥 Download PDF",
                data=st.session_state.current_pdf,
                file_name="customized_resume.pdf",
                mime="application/pdf"
            )
    
    with col2:
        st.markdown("### 💬 Chat Interface")
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        # Display chat history
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f"**You:** {message['content']}")
            else:
                st.markdown(f"**AI:** {message['content']}")
        
        # Chat input
        st.markdown("**Send a job description or ask me to update your resume:**")
        
        # Job description input
        job_description = st.text_area(
            "Paste the job description here:",
            height=200,
            placeholder="Enter the complete job description including requirements, responsibilities, and preferred skills..."
        )
        
        # Section selection
        st.markdown("**Select sections to update:**")
        col_a, col_b = st.columns(2)
        
        with col_a:
            update_experience = st.checkbox("Experience", value=True)
            update_skills = st.checkbox("Skills", value=True)
            update_summary = st.checkbox("Summary", value=True)
        
        with col_b:
            update_projects = st.checkbox("Projects", value=False)
            update_education = st.checkbox("Education", value=False)
            update_certifications = st.checkbox("Certifications", value=False)
        
        # Update button
        if st.button("🚀 Update Resume", type="primary", use_container_width=True):
            if not job_description.strip():
                st.error("Please enter a job description")
            else:
                # Add user message to chat
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": f"Update my resume for this job: {job_description[:100]}..."
                })
                
                # Update resume
                with st.spinner("🤖 AI is updating your resume..."):
                    try:
                        builder = st.session_state.resume_builder
                        sections_to_update = []
                        
                        if update_experience:
                            sections_to_update.append('experience')
                        if update_skills:
                            sections_to_update.append('skills')
                        if update_summary:
                            sections_to_update.append('summary')
                        if update_projects:
                            sections_to_update.append('projects')
                        if update_education:
                            sections_to_update.append('education')
                        if update_certifications:
                            sections_to_update.append('certifications')
                        
                        if not sections_to_update:
                            st.error("Please select at least one section to update")
                        else:
                            # Update sections
                            for section in sections_to_update:
                                builder.update_section(section, job_description)
                            
                            # Update current resume content
                            st.session_state.current_resume_content = builder.resume_content
                            
                            # Note: PDF compilation removed - use online compilers instead
                            
                            # Add AI response to chat
                            st.session_state.chat_history.append({
                                "role": "assistant",
                                "content": f"✅ Successfully updated {', '.join(sections_to_update)} sections! Your resume has been customized for this job description. The AI analyzed the tech stack and requirements to make your experience more relevant."
                            })
                            
                            st.success("Resume updated successfully!")
                            st.rerun()
                    
                    except Exception as e:
                        st.error(f"Error updating resume: {e}")
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": f"❌ Sorry, there was an error updating your resume: {str(e)}"
                        })
        
        # Additional options
        st.markdown("---")
        st.markdown("**Quick Actions:**")
        
        col_c, col_d, col_e = st.columns(3)
        
        with col_c:
            if st.button("🔄 Reset Resume", use_container_width=True):
                st.session_state.resume_builder = None
                st.session_state.current_pdf = None
                st.session_state.chat_history = []
                st.session_state.current_resume_content = ""
                st.rerun()
        
        with col_d:
            if st.button("📋 View Available Sections", use_container_width=True):
                builder = st.session_state.resume_builder
                sections = builder.get_available_sections()
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": f"Available sections in your resume: {', '.join(sections)}"
                })
                st.rerun()
        
        with col_e:
            if st.button("👁️ View Current Resume", use_container_width=True):
                if st.session_state.current_resume_content:
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": "Here's your current resume content. Paste a job description and click 'Update Resume' to customize it."
                    })
                else:
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": "No resume content loaded. Please check if resume_template.tex exists."
                    })
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("💡 **Tips:**")
    st.markdown("- Paste the complete job description for best results")
    "- The AI will analyze the tech stack and requirements automatically"
    "- Select multiple sections to get a comprehensive update"
    "- Download the PDF when you're satisfied with the changes"

if __name__ == "__main__":
    main()
