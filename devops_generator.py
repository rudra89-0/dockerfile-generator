import requests
import json
import re
from datetime import datetime

class DevOpsGenerator:
    """AI-Powered DevOps Configuration Generator using Local LLM"""
    
    def __init__(self, model="llama3", api_url="http://localhost:11434/api/generate"):
        self.model = model
        self.api_url = api_url
    
    def _call_llm(self, prompt, temperature=0.3):
        """Make API call to local LLM"""
        try:
            response = requests.post(
                self.api_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": temperature
                    }
                },
                timeout=120
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get("response", "")
                # Clean markdown formatting
                content = re.sub(r'^```[\w]*\n', '', content)
                content = re.sub(r'\n```$', '', content)
                return content.strip()
            else:
                return f"Error: {response.status_code}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def generate_dockerfile(self, language, requirements=""):
        """Generate production-ready Dockerfile"""
        prompt = f"""Generate a production-ready Dockerfile for a {language} application.
{f'Requirements: {requirements}' if requirements else ''}

Follow best practices:
- Use appropriate base image
- Multi-stage build if beneficial
- Minimize layers and image size
- Security considerations
- Proper dependency management

Return ONLY the Dockerfile content, no explanations."""
        
        return self._call_llm(prompt)
    
    def generate_docker_compose(self, services):
        """Generate docker-compose.yml file"""
        prompt = f"""Generate a docker-compose.yml file for the following services: {services}

Include:
- Proper service definitions
- Network configuration
- Volume mounts where needed
- Environment variables
- Health checks
- Restart policies

Return ONLY the docker-compose.yml content, no explanations."""
        
        return self._call_llm(prompt)
    
    def generate_kubernetes_deployment(self, app_name, replicas=3, port=8080):
        """Generate Kubernetes deployment YAML"""
        prompt = f"""Generate Kubernetes deployment YAML for an application named '{app_name}'.

Requirements:
- {replicas} replicas
- Container port: {port}
- Include deployment, service, and configmap
- Resource limits and requests
- Liveness and readiness probes
- Best practices for production

Return ONLY the YAML content, no explanations."""
        
        return self._call_llm(prompt)
    
    def generate_github_actions(self, language, deployment_target="docker"):
        """Generate GitHub Actions CI/CD pipeline"""
        prompt = f"""Generate a GitHub Actions workflow YAML for a {language} application.

Pipeline should include:
- Code checkout
- Build and test
- Security scanning
- Deploy to {deployment_target}
- Notifications on failure

Return ONLY the workflow YAML content, no explanations."""
        
        return self._call_llm(prompt)
    
    def generate_jenkins_pipeline(self, language, deployment_target="kubernetes"):
        """Generate Jenkinsfile"""
        prompt = f"""Generate a Jenkinsfile for a {language} application.

Pipeline stages:
- Checkout
- Build
- Test
- Security scan
- Docker build
- Deploy to {deployment_target}

Use declarative pipeline syntax. Return ONLY the Jenkinsfile content."""
        
        return self._call_llm(prompt)
    
    def generate_nginx_config(self, app_type="reverse_proxy", backend_port=8080):
        """Generate Nginx configuration"""
        prompt = f"""Generate an Nginx configuration for {app_type}.

Requirements:
- Backend port: {backend_port}
- SSL/TLS configuration
- Security headers
- Caching strategies
- Rate limiting
- Load balancing if multiple backends

Return ONLY the nginx.conf content, no explanations."""
        
        return self._call_llm(prompt)
    
    def generate_terraform(self, cloud_provider, resource_type):
        """Generate Terraform configuration"""
        prompt = f"""Generate Terraform configuration for {cloud_provider} to create {resource_type}.

Include:
- Provider configuration
- Resource definitions
- Variables
- Outputs
- Best practices for production

Return ONLY the Terraform .tf file content, no explanations."""
        
        return self._call_llm(prompt)


def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════╗
    ║   🤖 AI-Powered Multi-Tool DevOps Generator 🚀      ║
    ║   Powered by Local LLM (Llama3)                     ║
    ╚══════════════════════════════════════════════════════╝
    """
    print(banner)


def print_menu():
    """Print main menu"""
    menu = """
    📋 Available Generators:
    
    1. Generate Dockerfile
    2. Generate Docker Compose
    3. Generate Kubernetes Deployment
    4. Generate GitHub Actions Workflow
    5. Generate Jenkins Pipeline
    6. Generate Nginx Configuration
    7. Generate Terraform Files
    0. Exit
    """
    print(menu)


def save_to_file(content, filename):
    """Save generated content to file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Saved to: {filename}")
        return True
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return False


def main():
    """Main application loop"""
    print_banner()
    
    generator = DevOpsGenerator()
    
    print("🔌 Testing connection to Ollama...")
    test_response = generator._call_llm("Say 'Connection successful'")
    if "Error" in test_response:
        print(f"❌ {test_response}")
        print("\n💡 Make sure Ollama is running: docker start ollama")
        return
    print("✅ Connected to Local LLM\n")
    
    while True:
        print_menu()
        choice = input("\n👉 Select option (0-7): ").strip()
        
        if choice == "0":
            print("\n👋 Thanks for using DevOps Generator!")
            break
        
        elif choice == "1":
            print("\n📦 DOCKERFILE GENERATOR")
            language = input("Language (e.g., Python, Node.js): ")
            requirements = input("Requirements (optional): ")
            
            print("\n🤖 Generating...")
            content = generator.generate_dockerfile(language, requirements)
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "Dockerfile")
        
        elif choice == "2":
            print("\n🐳 DOCKER COMPOSE GENERATOR")
            services = input("Services (e.g., nginx, postgres, redis): ")
            
            print("\n🤖 Generating...")
            content = generator.generate_docker_compose(services)
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "docker-compose.yml")
        
        elif choice == "3":
            print("\n☸️ KUBERNETES DEPLOYMENT")
            app_name = input("App name: ")
            replicas = input("Replicas (default 3): ") or "3"
            port = input("Port (default 8080): ") or "8080"
            
            print("\n🤖 Generating...")
            content = generator.generate_kubernetes_deployment(app_name, int(replicas), int(port))
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, f"{app_name}-k8s.yaml")
        
        elif choice == "4":
            print("\n🔄 GITHUB ACTIONS")
            language = input("Language: ")
            target = input("Deploy to (docker/kubernetes): ") or "docker"
            
            print("\n🤖 Generating...")
            content = generator.generate_github_actions(language, target)
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "github-actions.yml")
        
        elif choice == "5":
            print("\n🔧 JENKINS PIPELINE")
            language = input("Language: ")
            target = input("Deploy to: ") or "kubernetes"
            
            print("\n🤖 Generating...")
            content = generator.generate_jenkins_pipeline(language, target)
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "Jenkinsfile")
        
        elif choice == "6":
            print("\n🌐 NGINX CONFIG")
            app_type = input("Type (reverse_proxy/load_balancer): ") or "reverse_proxy"
            port = input("Backend port: ") or "8080"
            
            print("\n🤖 Generating...")
            content = generator.generate_nginx_config(app_type, int(port))
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "nginx.conf")
        
        elif choice == "7":
            print("\n☁️ TERRAFORM")
            cloud = input("Cloud (aws/azure/gcp): ")
            resource = input("Resource (e.g., EC2, S3): ")
            
            print("\n🤖 Generating...")
            content = generator.generate_terraform(cloud, resource)
            print("\n" + "="*60)
            print(content)
            print("="*60)
            
            if input("\nSave? (y/n): ").lower() == 'y':
                save_to_file(content, "main.tf")
        
        else:
            print("❌ Invalid option")
        
        print("\n" + "-"*60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
    except Exception as e:
        print(f"\n❌ Error: {e}")
