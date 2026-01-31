"""
AI Service - Gemini API Integration for LearnSphere
"""

import google.generativeai as genai
from config import GEMINI_API_KEY
import json
import re


class AIService:
    """Service for generating AI-powered learning content using Gemini."""
    
    def __init__(self):
        self.model = None
        self._initialize()
    
    def _initialize(self):
        """Initialize the Gemini model."""
        if GEMINI_API_KEY:
            genai.configure(api_key=GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-2.0-flash')
            print("[INFO] Gemini AI initialized successfully!")
        else:
            print("WARN: GEMINI_API_KEY not set. AI features will be limited.")
    
    def generate_text_explanation(self, topic: str, level: str = "beginner") -> dict:
        """Generate a text explanation for an ML topic."""
        level_instructions = {
            "beginner": "Use simple language, everyday analogies, and avoid heavy math. Explain like teaching a curious beginner.",
            "intermediate": "Include technical details, algorithm intuition, and practical examples. Assume familiarity with basic ML concepts.",
            "advanced": "Provide deep technical insights, optimization strategies, mathematical foundations, and trade-offs."
        }
        
        prompt = f"""You are an expert Machine Learning educator for LearnSphere.

Generate a comprehensive explanation for the topic: "{topic}"

Level: {level.upper()}
Instructions: {level_instructions.get(level, level_instructions['beginner'])}

Provide your response in this exact JSON format:
{{
    "title": "{topic}",
    "overview": "2-3 sentences explaining what this topic is and why it matters",
    "explanation": "Detailed explanation (3-5 paragraphs, well-structured)",
    "key_concepts": ["concept1", "concept2", "concept3"],
    "practical_example": "A real-world example where this is used",
    "tips": ["tip1", "tip2", "tip3"]
}}

Return ONLY valid JSON, no markdown code blocks."""

        return self._generate_json_response(prompt, {
            "title": topic,
            "overview": f"{topic} is a fundamental concept in Machine Learning.",
            "explanation": f"This is where the detailed explanation of {topic} would appear.",
            "key_concepts": ["Concept 1", "Concept 2", "Concept 3"],
            "practical_example": "This concept is used in various ML applications.",
            "tips": ["Start with the basics", "Practice with examples", "Build projects"]
        })
    
    def generate_code(self, topic: str, complexity: str = "intermediate") -> dict:
        """Generate Python ML code for a topic."""
        prompt = f"""You are an expert Python ML engineer for LearnSphere.

Generate a practical Python code example for: "{topic}"
Complexity: {complexity}

Use NumPy, Pandas, and/or Scikit-learn as appropriate.

Provide your response in this exact JSON format:
{{
    "title": "Python Implementation: {topic}",
    "description": "Brief description of what this code does",
    "code": "# Complete Python code with detailed inline comments\\nimport numpy as np\\n...",
    "dependencies": ["numpy", "pandas", "scikit-learn"],
    "how_to_run": ["Step 1: Install dependencies", "Step 2: Run the script"],
    "expected_output": "Description of what the user will see when running this code"
}}

Return ONLY valid JSON, no markdown code blocks. Ensure the code field contains valid Python with proper escaping."""

        return self._generate_json_response(prompt, {
            "title": f"Python Implementation: {topic}",
            "description": f"A practical implementation of {topic} in Python.",
            "code": f"# {topic} Implementation\\nimport numpy as np\\nimport pandas as pd\\nfrom sklearn.model_selection import train_test_split\\n\\n# Sample implementation\\nprint('Hello, ML!')",
            "dependencies": ["numpy", "pandas", "scikit-learn"],
            "how_to_run": ["Install required packages: pip install numpy pandas scikit-learn", "Run the script: python example.py"],
            "expected_output": "The code will demonstrate the basic implementation."
        })
    
    def generate_audio_script(self, topic: str, duration: str = "2 minutes") -> dict:
        """Generate an audio learning script."""
        prompt = f"""You are a podcast host explaining Machine Learning concepts for LearnSphere.

Create a {duration} audio script explaining: "{topic}"

Style: Conversational, engaging, clear. Like explaining to a friend who's learning ML.

Provide your response in this exact JSON format:
{{
    "title": "Audio Lesson: {topic}",
    "duration": "{duration}",
    "script": "The complete narration script with natural pauses marked as [pause]...",
    "key_takeaways": ["takeaway1", "takeaway2", "takeaway3"],
    "suggested_next_listen": "Related topic to explore next"
}}

Return ONLY valid JSON, no markdown code blocks."""

        return self._generate_json_response(prompt, {
            "title": f"Audio Lesson: {topic}",
            "duration": duration,
            "script": f"Welcome to LearnSphere! Today we're exploring {topic}. [pause] Let me break this down for you in simple terms...",
            "key_takeaways": ["Understanding the core concept", "Practical applications", "Next steps for learning"],
            "suggested_next_listen": "Related ML topics"
        })
    
    def generate_visual_description(self, topic: str, viz_type: str = "diagram") -> dict:
        """Generate visual learning content description."""
        prompt = f"""You are a data visualization expert for LearnSphere.

Describe how to visualize the ML concept: "{topic}"
Visualization type: {viz_type}

Provide your response in this exact JSON format:
{{
    "title": "Visual Guide: {topic}",
    "visualization_type": "{viz_type}",
    "description": "What the visualization shows and why it helps understand the concept",
    "components": ["component1 - description", "component2 - description"],
    "color_scheme": "Suggested colors and what they represent",
    "interpretation_guide": "How to read and understand this visualization",
    "mermaid_diagram": "A mermaid.js diagram code if applicable, or empty string"
}}

Return ONLY valid JSON, no markdown code blocks."""

        return self._generate_json_response(prompt, {
            "title": f"Visual Guide: {topic}",
            "visualization_type": viz_type,
            "description": f"This visualization helps understand {topic} through a clear {viz_type}.",
            "components": ["Input data - The starting point", "Processing - The transformation", "Output - The result"],
            "color_scheme": "Blue for input, green for processing, orange for output",
            "interpretation_guide": "Follow the flow from left to right to understand the concept.",
            "mermaid_diagram": """graph LR
    A[Input Data] --> B[Processing]
    B --> C[Output]
    style A fill:#dbeafe,stroke:#2563eb,stroke-width:2px
    style B fill:#dcfce7,stroke:#16a34a,stroke-width:2px
    style C fill:#fce7f3,stroke:#db2777,stroke-width:2px"""
        })
    
    def answer_question(self, question: str, context: str = "") -> str:
        """Answer a learner's question."""
        prompt = f"""You are a helpful ML tutor for LearnSphere.

Context: {context if context else "General Machine Learning"}

Student's Question: {question}

Provide a clear, educational answer. Be concise but thorough. Use examples when helpful."""

        if not self.model:
            return "AI service is not configured. Please set your GEMINI_API_KEY."
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}"
    
    def _generate_json_response(self, prompt: str, fallback: dict) -> dict:
        """Generate a JSON response from the model."""
        if not self.model:
            return fallback
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            # Clean up markdown code blocks if present
            if text.startswith("```"):
                text = re.sub(r'^```(?:json)?\s*', '', text)
                text = re.sub(r'\s*```$', '', text)
            
            return json.loads(text)
        except json.JSONDecodeError:
            print(f"Failed to parse JSON response")
            return fallback
        except Exception as e:
            print(f"AI generation error: {e}")
            return fallback


# Singleton instance
ai_service = AIService()
