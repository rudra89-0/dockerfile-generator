# 🐳 AI-Powered Dockerfile Generator

An intelligent tool that automatically generates production-ready Dockerfiles for any project using locally hosted Large Language Models (LLMs) via Ollama. This project demonstrates the integration of AI into DevOps workflows while maintaining privacy and security through local model execution.

## 🌟 Features

- **Automatic Dockerfile Generation**: Create optimized Dockerfiles for any programming language
- **Local LLM Processing**: Uses Ollama to run models locally - no API keys or internet required
- **Best Practice Enforcement**: Generates Dockerfiles following Docker best practices
- **Multi-Language Support**: Works with Python, Node.js, Java, Go, and more
- **Customizable Requirements**: Specify additional requirements for tailored Dockerfiles
- **Privacy First**: All processing happens locally on your machine

## 🛠️ Technologies Used

- **Python 3.x** - Core scripting language
- **Docker** - Container runtime
- **Ollama** - Local LLM inference engine
- **Llama 3 / Mistral** - Large Language Models
- **requests** - HTTP library for API calls

## 📋 Prerequisites

- Docker Desktop (Windows/Mac) or Docker Engine (Linux)
- Python 3.8 or higher
- 8GB+ RAM recommended for running LLMs
- 10GB+ free disk space for models

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/dockerfile-generator.git
cd dockerfile-generator
```

### 2. Set Up Python Environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Start Ollama Container

```bash
docker run -d --name ollama -p 11434:11434 -v ollama:/root/.ollama ollama/ollama
```

### 4. Pull a Language Model

```bash
docker exec -it ollama ollama pull llama3
```

**Alternative models:**
- `mistral` - Faster, smaller model
- `codellama` - Specialized for code generation
- `gemma` - Google's efficient model

### 5. Verify Installation

Check if Ollama is running:
```bash
curl http://localhost:11434
```

You should see: `Ollama is running`

## 💻 Usage

### Basic Usage

Run the generator:
```bash
python dockerfile_generator.py
```

**Example interaction:**
```
Enter programming language: Python
Enter custom requirements: Flask web app with gunicorn

🤖 Generating Dockerfile... This may take 30-60 seconds...
```

### Generated Dockerfile Example

For a Python Flask application, the tool generates:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
```

### Testing the Generated Dockerfile

```bash
# Build the image
docker build -t my-app .

# Run the container
docker run -p 8080:8080 my-app
```

## 📁 Project Structure

```
dockerfile-generator/
│
├── dockerfile_generator.py    # Main script
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── .gitignore                # Git ignore file
├── venv/                     # Virtual environment (not committed)
└── examples/                 # Example generated Dockerfiles
    ├── python-flask/
    ├── nodejs-express/
    └── java-spring/
```

## 🎯 Use Cases

1. **Rapid Prototyping**: Quickly containerize new projects
2. **Learning Docker**: Understand Dockerfile best practices through examples
3. **CI/CD Integration**: Automate Dockerfile creation in pipelines
4. **Multi-Language Projects**: Generate consistent Dockerfiles across different tech stacks
5. **DevOps Automation**: Reduce manual configuration time

## 🔧 Configuration

### Changing the LLM Model

Edit `dockerfile_generator.py` and modify the model parameter:

```python
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "mistral",  # Change this to your preferred model
        "prompt": prompt,
        "stream": False
    }
)
```

### Custom Prompts

Customize the prompt in the `generate_dockerfile()` function to enforce specific requirements or coding standards.

## 🚧 Roadmap

- [ ] Web UI using Streamlit or Flask
- [ ] Dockerfile explanation feature
- [ ] Dockerfile optimization suggestions
- [ ] Support for Docker Compose generation
- [ ] Integration with CI/CD platforms (GitHub Actions, Jenkins)
- [ ] Multi-file project analysis
- [ ] Dockerfile validation and linting
- [ ] Template library for common frameworks

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai/) - For providing an easy way to run LLMs locally
- [Meta AI](https://ai.meta.com/) - For the Llama models
- [Mistral AI](https://mistral.ai/) - For the Mistral models
- Docker community for containerization best practices

## 📧 Contact

Brendan Rodrigues - [@yourtwitter](https://twitter.com/yourtwitter) - rodriguesbrendan644@gmail.com

Project Link: [https://github.com/rudra89-0/dockerfile-generator](https://github.com/rudra89-0/dockerfile-generator)

## 🐛 Known Issues

- Large models may take 30-60 seconds to generate responses
- First-time model downloads can be several GB
- Requires Docker Desktop to be running

## 💡 Tips

- Use `codellama` model for better code generation
- Specify detailed requirements for more accurate Dockerfiles
- Review and test generated Dockerfiles before production use
- Keep Ollama container running for faster generation times

---

**⭐ If you found this project helpful, please consider giving it a star!**