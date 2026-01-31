"""
LearnSphere Flask - AI-Powered ML Learning Platform
Main Application
"""

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
import sys

# Load environment variables
load_dotenv()

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import SECRET_KEY, DEBUG, HOST, PORT, LEARNING_PATHS, SKILL_LEVELS
from ai_service import ai_service
from topic_service import topic_service

# Initialize Flask app
app = Flask(__name__)
app.secret_key = SECRET_KEY

# =============================================================================
# Template Helpers
# =============================================================================

@app.context_processor
def inject_globals():
    """Inject global variables into all templates."""
    return {
        'skill_levels': SKILL_LEVELS,
        'learning_paths': LEARNING_PATHS,
        'topics': topic_service.get_topic_names()
    }

# =============================================================================
# Page Routes
# =============================================================================

@app.route('/')
def home():
    """Home page with learning mode selection."""
    topics = topic_service.get_topic_names()
    return render_template('index.html', topics=topics)


@app.route('/text')
def text_explanation():
    """Text explanation page."""
    topics = topic_service.get_topic_names()
    return render_template('text.html', topics=topics)


@app.route('/code')
def code_generation():
    """Code generation page."""
    topics = topic_service.get_topic_names()
    return render_template('code.html', topics=topics)


@app.route('/audio')
def audio_learning():
    """Audio learning page."""
    topics = topic_service.get_topic_names()
    return render_template('audio.html', topics=topics)


@app.route('/visual')
def visual_learning():
    """Visual learning page."""
    topics = topic_service.get_topic_names()
    return render_template('visual.html', topics=topics)

# =============================================================================
# API Routes
# =============================================================================

@app.route('/api/topics', methods=['GET'])
def api_get_topics():
    """Get all available topics."""
    return jsonify({
        "success": True,
        "topics": topic_service.get_topic_names()
    })


@app.route('/api/topic/<topic_id>', methods=['GET'])
def api_get_topic(topic_id):
    """Get details for a specific topic."""
    topic = topic_service.get_topic_by_id(topic_id)
    if topic:
        return jsonify({"success": True, "topic": topic})
    return jsonify({"success": False, "error": "Topic not found"}), 404


@app.route('/api/generate/text', methods=['POST'])
def api_generate_text():
    """Generate text explanation for a topic."""
    data = request.get_json()
    topic = data.get('topic', '')
    level = data.get('level', 'beginner')
    use_ai = data.get('use_ai', False)
    
    if not topic:
        return jsonify({"success": False, "error": "Topic is required"}), 400
    
    # Try to get from pre-loaded content first
    topic_data = topic_service.get_topic_by_id(topic)
    
    if topic_data and not use_ai:
        # Use pre-loaded content
        result = topic_service.get_explanation(topic, level)
        result["source"] = "preloaded"
        return jsonify({"success": True, "data": result})
    else:
        # Generate with AI
        result = ai_service.generate_text_explanation(topic, level)
        result["source"] = "ai_generated"
        return jsonify({"success": True, "data": result})


@app.route('/api/generate/code', methods=['POST'])
def api_generate_code():
    """Generate code example for a topic."""
    data = request.get_json()
    topic = data.get('topic', '')
    complexity = data.get('complexity', 'intermediate')
    use_ai = data.get('use_ai', False)
    
    if not topic:
        return jsonify({"success": False, "error": "Topic is required"}), 400
    
    # Try pre-loaded content first
    topic_data = topic_service.get_topic_by_id(topic)
    
    if topic_data and not use_ai:
        result = topic_service.get_code_example(topic)
        result["source"] = "preloaded"
        return jsonify({"success": True, "data": result})
    else:
        result = ai_service.generate_code(topic, complexity)
        result["source"] = "ai_generated"
        return jsonify({"success": True, "data": result})


@app.route('/api/generate/audio', methods=['POST'])
def api_generate_audio():
    """Generate audio script for a topic."""
    data = request.get_json()
    topic = data.get('topic', '')
    duration = data.get('duration', '2 minutes')
    use_ai = data.get('use_ai', False)
    
    if not topic:
        return jsonify({"success": False, "error": "Topic is required"}), 400
    
    topic_data = topic_service.get_topic_by_id(topic)
    
    if topic_data and not use_ai:
        result = topic_service.get_audio_script(topic)
        result["source"] = "preloaded"
        return jsonify({"success": True, "data": result})
    else:
        result = ai_service.generate_audio_script(topic, duration)
        result["source"] = "ai_generated"
        return jsonify({"success": True, "data": result})


@app.route('/api/generate/visual', methods=['POST'])
def api_generate_visual():
    """Generate visual learning content."""
    data = request.get_json()
    topic = data.get('topic', '')
    viz_type = data.get('viz_type', 'diagram')
    use_ai = data.get('use_ai', False)
    
    if not topic:
        return jsonify({"success": False, "error": "Topic is required"}), 400
    
    topic_data = topic_service.get_topic_by_id(topic)
    
    if topic_data and not use_ai:
        result = topic_service.get_visual_aids(topic)
        result["source"] = "preloaded"
        return jsonify({"success": True, "data": result})
    else:
        result = ai_service.generate_visual_description(topic, viz_type)
        result["source"] = "ai_generated"
        return jsonify({"success": True, "data": result})


@app.route('/api/ask', methods=['POST'])
def api_ask_question():
    """Answer a user's question."""
    data = request.get_json()
    question = data.get('question', '')
    context = data.get('context', '')
    
    if not question:
        return jsonify({"success": False, "error": "Question is required"}), 400
    
    answer = ai_service.answer_question(question, context)
    return jsonify({"success": True, "answer": answer})


@app.route('/api/recommendations/<topic_id>', methods=['GET'])
def api_get_recommendations(topic_id):
    """Get learning path recommendations."""
    recommendations = topic_service.get_recommendations(topic_id)
    return jsonify({"success": True, "data": recommendations})


@app.route('/api/search', methods=['GET'])
def api_search_topics():
    """Search topics."""
    query = request.args.get('q', '')
    if not query:
        return jsonify({"success": True, "results": []})
    
    results = topic_service.search_topics(query)
    return jsonify({"success": True, "results": results})


# =============================================================================
# Error Handlers
# =============================================================================

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500


# =============================================================================
# Main Entry Point
# =============================================================================

if __name__ == '__main__':
    print("""
    ==============================================================
                                                              
        LearnSphere - AI-Powered ML Learning Platform           
        Flask Edition                                              
                                                              
        Starting server on http://localhost:5000                   
                                                              
    ==============================================================
    """)
    
    app.run(host=HOST, port=PORT, debug=DEBUG)
