import requests
import json
import re

def generate_dockerfile(language, custom_requirements=""):
    """
    Generate Dockerfile using local LLM via Ollama
    """
    prompt = f"""
    Generate a production-ready Dockerfile for a {language} application.
    {f'Additional requirements: {custom_requirements}' if custom_requirements else ''}
    
    Follow best practices including:
    - Use appropriate base image
    - Multi-stage build if beneficial
    - Minimize layers
    - Proper dependency management
    - Security considerations
    
    Return ONLY the Dockerfile content. Do not include markdown formatting, code blocks, or explanations.
    Start directly with FROM instruction.
    """
    
    print("Connecting to Ollama...")
    
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            dockerfile_content = result.get("response", "")
            
            # Clean up markdown formatting
            dockerfile_content = re.sub(r'^```[\w]*\n', '', dockerfile_content)  # Remove opening ```
            dockerfile_content = re.sub(r'\n```$', '', dockerfile_content)      # Remove closing ```
            dockerfile_content = dockerfile_content.strip()
            
            return dockerfile_content
        else:
            return f"Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"

# Main program
if __name__ == "__main__":
    print("=== Dockerfile Generator using Local LLM ===\n")
    
    language = input("Enter programming language (e.g., Python, Node.js, Java, Go): ")
    custom_req = input("Enter custom requirements (optional, press Enter to skip): ")
    
    print("\n🤖 Generating Dockerfile... This may take 30-60 seconds...\n")
    dockerfile_content = generate_dockerfile(language, custom_req)
    
    print("=" * 60)
    print(dockerfile_content)
    print("=" * 60)
    
    # Save to file
    save = input("\nSave to Dockerfile? (y/n): ")
    if save.lower() == 'y':
        with open("Dockerfile", "w") as f:
            f.write(dockerfile_content)
        print("✅ Dockerfile saved successfully!")
    else:
        print("Dockerfile not saved.")