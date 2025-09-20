#!/usr/bin/env python3
"""
LaTeX to PDF Compiler
Compiles LaTeX resume files to PDF format
"""

import os
import subprocess
import sys
from pathlib import Path

def check_latex_installation():
    """Check if LaTeX is installed on the system"""
    try:
        result = subprocess.run(['pdflatex', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ LaTeX (pdflatex) is installed")
            return True
        else:
            print("❌ LaTeX (pdflatex) not found")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ LaTeX (pdflatex) not found")
        return False

def compile_latex_to_pdf(tex_file_path, output_dir="output"):
    """
    Compile a LaTeX file to PDF
    
    Args:
        tex_file_path: Path to the .tex file
        output_dir: Directory to save the PDF
    """
    tex_file = Path(tex_file_path)
    
    if not tex_file.exists():
        print(f"❌ LaTeX file not found: {tex_file_path}")
        return False
    
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(exist_ok=True)
    
    # Get the base name without extension
    base_name = tex_file.stem
    pdf_name = f"{base_name}.pdf"
    
    print(f"🔄 Compiling {tex_file.name} to PDF...")
    
    try:
        # Change to the directory containing the tex file
        tex_dir = tex_file.parent
        tex_filename = tex_file.name
        
        # Run pdflatex twice (first pass for references, second for final output)
        for pass_num in [1, 2]:
            print(f"   Pass {pass_num}/2...")
            result = subprocess.run([
                'pdflatex',
                '-interaction=nonstopmode',
                '-output-directory', output_dir,
                tex_filename
            ], cwd=tex_dir, capture_output=True, text=True, timeout=60)
            
            if result.returncode != 0:
                print(f"❌ LaTeX compilation failed on pass {pass_num}")
                print("Error output:")
                print(result.stderr)
                return False
        
        # Check if PDF was created
        pdf_path = Path(output_dir) / pdf_name
        if pdf_path.exists():
            print(f"✅ PDF created successfully: {pdf_path}")
            print(f"📁 File size: {pdf_path.stat().st_size / 1024:.1f} KB")
            return True
        else:
            print("❌ PDF file was not created")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ LaTeX compilation timed out")
        return False
    except Exception as e:
        print(f"❌ Error during compilation: {e}")
        return False

def compile_all_resumes():
    """Compile all .tex files in the output directory"""
    output_dir = Path("output")
    
    if not output_dir.exists():
        print("❌ Output directory not found")
        return
    
    tex_files = list(output_dir.glob("*.tex"))
    
    if not tex_files:
        print("❌ No .tex files found in output directory")
        print("Run the resume builder first to generate .tex files")
        return
    
    print(f"📁 Found {len(tex_files)} .tex files to compile")
    print("=" * 50)
    
    successful = 0
    failed = 0
    
    for tex_file in tex_files:
        print(f"\n🔄 Compiling {tex_file.name}...")
        if compile_latex_to_pdf(tex_file, "output"):
            successful += 1
        else:
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Compilation Summary:")
    print(f"✅ Successful: {successful}")
    print(f"❌ Failed: {failed}")
    
    if successful > 0:
        print(f"\n📁 PDF files saved in: {output_dir.absolute()}")

def main():
    """Main function"""
    print("📄 LaTeX to PDF Compiler")
    print("=" * 30)
    
    # Check if LaTeX is installed
    if not check_latex_installation():
        print("\n❌ LaTeX is not installed on your system.")
        print("\nTo install LaTeX:")
        print("• macOS: brew install --cask mactex")
        print("• Ubuntu/Debian: sudo apt-get install texlive-full")
        print("• Windows: Download from https://miktex.org/")
        return
    
    print()
    
    # Check if there are any .tex files to compile
    output_dir = Path("output")
    if output_dir.exists():
        tex_files = list(output_dir.glob("*.tex"))
        if tex_files:
            compile_all_resumes()
        else:
            print("❌ No .tex files found in output directory")
            print("Run the resume builder first:")
            print("python3 my_resume_update.py")
    else:
        print("❌ Output directory not found")
        print("Run the resume builder first:")
        print("python3 my_resume_update.py")

if __name__ == "__main__":
    main()
