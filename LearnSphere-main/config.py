# LearnSphere Flask - Configuration
import os

# Gemini API Configuration
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

# Flask Configuration
SECRET_KEY = os.environ.get("SECRET_KEY", "learnsphere-secret-key-2024")
DEBUG = True
HOST = "0.0.0.0"
PORT = 5000

# Content Settings
DEFAULT_SKILL_LEVEL = "beginner"
SKILL_LEVELS = ["beginner", "intermediate", "advanced"]

# Learning Paths
LEARNING_PATHS = {
    "foundations": {"name": "Foundations", "icon": "📐", "color": "#22c55e"},
    "core_ml": {"name": "Core ML", "icon": "🧠", "color": "#6366f1"},
    "advanced_ml": {"name": "Advanced ML", "icon": "🚀", "color": "#f59e0b"},
    "deep_learning": {"name": "Deep Learning", "icon": "🔮", "color": "#ec4899"},
    "applied_ai": {"name": "Applied AI", "icon": "💼", "color": "#14b8a6"}
}
