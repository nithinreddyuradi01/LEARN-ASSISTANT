# 🎓 LearnSphere

> **AI-Powered Machine Learning Education Platform**

LearnSphere is a modern, adaptive learning platform designed to teach Machine Learning concepts using the power of Generative AI. Built with Flask and Google's Gemini AI, it offers a personalized education experience through text, code, audio, and visual learning modes.

![LearnSphere Home](static/images/screenshot_home.png)
*(Note: Add screenshots to static/images/ folder)*

## ✨ Key Features

- **📝 Text Explanations**: Adaptive AI explanations tailored to Beginner, Intermediate, and Advanced levels.
- **💻 Code Generation**: Live Python code examples with inline comments, dependencies, and execution instructions.
- **🎧 Audio Lessons**: Podcast-style scripts generated for any ML topic, perfect for on-the-go learning.
- **📊 Visual Learning**: AI-generated diagrams and flowcharts using Mermaid.js integration.
- **🤖 Gemini AI Integration**: Powered by Google's Gemini Flash model for high-speed, accurate content generation.
- **🎨 Premium UI/UX**: A polished, responsive design with a dark/light mode aesthetic (Indigo/Purple theme).

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A Google Cloud API Key for Gemini (Get one [here](https://aistudio.google.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/learnsphere.git
   cd learnsphere
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   - Rename `.env.example` to `.env`
   - Add your Gemini API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     SECRET_KEY=your_secret_key_here
     ```

4. **Run the Application**
   ```bash
   python app.py
   ```

5. **Access the App**
   Open your browser and navigate to `http://localhost:5000`

## 📂 Project Structure

```
learnsphere-flask/
├── app.py                 # Main Flask application entry point
├── ai_service.py          # Gemini AI service integration
├── topic_service.py       # ML Topic database management
├── config.py              # Configuration settings
├── requirements.txt       # Project dependencies
├── static/                # Static assets (CSS, JS, Images)
└── templates/             # HTML Templates (Jinja2)
```

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **AI Engine**: Google Gemini Pro/Flash
- **Frontend**: HTML5, CSS3, JavaScript, Mermaid.js
- **Styling**: Custom CSS Design System

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
