#!/bin/bash

echo "🔧 Installing missing LaTeX packages for your resume template..."

# Update tlmgr first
echo "📦 Updating tlmgr..."
sudo tlmgr update --self

# Install required packages
echo "📦 Installing required packages..."
sudo tlmgr install fullpage titlesec marvosym enumitem hyperref fancyhdr babel tabularx fontawesome5 multicol

echo "✅ LaTeX packages installed!"
echo "🔄 Testing your resume template..."

# Test compilation
cd /Users/anoopreddykunta/Projects/ResumeAI
pdflatex -interaction=nonstopmode -output-directory output resume_template.tex

if [ $? -eq 0 ]; then
    echo "✅ Your resume template compiles successfully!"
    echo "📁 PDF saved to: output/resume_template.pdf"
else
    echo "❌ Compilation failed. Check the error messages above."
fi
