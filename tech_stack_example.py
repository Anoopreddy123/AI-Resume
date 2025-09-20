#!/usr/bin/env python3
"""
Example demonstrating tech stack analysis and resume customization
"""

import os
from resume_builder import ResumeBuilder

def analyze_tech_stack_example():
    """Example showing how the system analyzes tech stack from job descriptions"""
    
    # Example job description with specific tech stack
    job_description = """
    Senior Backend Engineer - FinTech Startup
    
    We are looking for a Senior Backend Engineer to join our growing fintech team.
    
    Requirements:
    - 5+ years of experience in backend development
    - Strong experience with Java, Spring Boot, and microservices architecture
    - Experience with AWS (EC2, S3, Lambda, RDS)
    - Knowledge of Docker, Kubernetes, and CI/CD pipelines
    - Experience with message queues (Kafka, RabbitMQ)
    - Database experience with PostgreSQL and Redis
    - Experience with REST APIs and GraphQL
    - Knowledge of security best practices (OAuth2, JWT)
    - Experience with monitoring tools (Prometheus, Grafana)
    - Bachelor's degree in Computer Science or related field
    - Experience in fintech or financial services preferred
    """
    
    print("🔍 Tech Stack Analysis Example")
    print("=" * 50)
    print("\nJob Description:")
    print(job_description)
    
    print("\n📋 Extracted Tech Stack:")
    print("- Programming Languages: Java")
    print("- Frameworks: Spring Boot")
    print("- Architecture: Microservices")
    print("- Cloud: AWS (EC2, S3, Lambda, RDS)")
    print("- Containers: Docker, Kubernetes")
    print("- DevOps: CI/CD pipelines")
    print("- Messaging: Kafka, RabbitMQ")
    print("- Databases: PostgreSQL, Redis")
    print("- APIs: REST APIs, GraphQL")
    print("- Security: OAuth2, JWT")
    print("- Monitoring: Prometheus, Grafana")
    print("- Industry: FinTech")
    
    print("\n🎯 Resume Customization Strategy:")
    print("1. Experience section will emphasize:")
    print("   - Java/Spring Boot projects")
    print("   - AWS cloud experience")
    print("   - Microservices architecture")
    print("   - Financial services experience")
    
    print("\n2. Skills section will prioritize:")
    print("   - Java, Spring Boot (first)")
    print("   - AWS services")
    print("   - Docker, Kubernetes")
    print("   - PostgreSQL, Redis")
    print("   - Kafka, REST APIs")
    
    print("\n3. Projects section will highlight:")
    print("   - FinTech-related projects")
    print("   - Microservices implementations")
    print("   - AWS deployments")
    print("   - Real-time data processing")

def run_resume_update_example():
    """Example of running the resume update with tech stack analysis"""
    
    # Set your API key
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ Please set GEMINI_API_KEY environment variable")
        return
    
    # Initialize resume builder
    builder = ResumeBuilder(api_key, "resume_template.tex")
    builder.extract_sections()
    
    # Example job description
    job_description = """
    Software Engineer - Cloud Infrastructure
    
    We are seeking a Software Engineer to work on our cloud infrastructure team.
    
    Required Skills:
    - Python, Go, or Java
    - Kubernetes, Docker
    - AWS (EC2, S3, Lambda, CloudFormation)
    - Terraform, Ansible
    - CI/CD (Jenkins, GitHub Actions)
    - Monitoring (Prometheus, Grafana, ELK Stack)
    - Experience with microservices
    - Knowledge of security best practices
    """
    
    print("\n🚀 Running Resume Update Example")
    print("=" * 40)
    
    # Update experience section
    print("Updating experience section...")
    builder.update_section('experience', job_description)
    
    # Update skills section
    print("Updating skills section...")
    builder.update_section('skills', job_description)
    
    # Update summary section
    print("Updating summary section...")
    builder.update_section('summary', job_description)
    
    # Save updated resume
    output_path = "output/cloud_infrastructure_resume.tex"
    builder.save_resume(output_path)
    print(f"\n✅ Updated resume saved to: {output_path}")

if __name__ == "__main__":
    # Run tech stack analysis example
    analyze_tech_stack_example()
    
    # Uncomment to run actual resume update (requires API key)
    # run_resume_update_example()
    
    print("\n💡 To run the actual resume update:")
    print("1. Set your GEMINI_API_KEY environment variable")
    print("2. Uncomment the run_resume_update_example() call")
    print("3. Run the script again")
