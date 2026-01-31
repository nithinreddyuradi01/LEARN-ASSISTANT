"""
Topic Service - Manages ML topic content for LearnSphere
"""

import json
import os
from typing import Dict, List, Optional


class TopicService:
    """Service for managing ML topic content."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.topics = {}
        self._load_topics()
    
    def _load_topics(self):
        """Load topics from JSON file."""
        topics_file = os.path.join(self.data_dir, "ml_topics.json")
        
        if os.path.exists(topics_file):
            with open(topics_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for topic in data.get("topics", []):
                    self.topics[topic["id"]] = topic
            print(f"[INFO] Loaded {len(self.topics)} ML topics")
        else:
            print(f"[WARN] Topics file not found: {topics_file}")
    
    def get_all_topics(self) -> List[Dict]:
        """Get all topics."""
        return list(self.topics.values())
    
    def get_topic_by_id(self, topic_id: str) -> Optional[Dict]:
        """Get a specific topic by ID."""
        return self.topics.get(topic_id)
    
    def get_topic_names(self) -> List[Dict]:
        """Get list of topic names and IDs for dropdowns."""
        return [
            {"id": t["id"], "name": t["topic_name"], "difficulty": t["difficulty"]}
            for t in self.topics.values()
        ]
    
    def get_topics_by_difficulty(self, difficulty: str) -> List[Dict]:
        """Get topics filtered by difficulty level."""
        return [t for t in self.topics.values() if t["difficulty"] == difficulty]
    
    def get_topics_by_learning_path(self, path: str) -> List[Dict]:
        """Get topics filtered by learning path."""
        return [t for t in self.topics.values() if t["learning_path"] == path]
    
    def get_explanation(self, topic_id: str, level: str = "beginner") -> Dict:
        """Get explanation for a topic at specified level."""
        topic = self.get_topic_by_id(topic_id)
        if not topic:
            return {"error": "Topic not found"}
        
        return {
            "topic_name": topic["topic_name"],
            "overview": topic["overview"],
            "explanation": topic["concept_explanation"].get(level, topic["concept_explanation"]["beginner"]),
            "key_concepts": topic["key_concepts"],
            "practical_example": topic["practical_example"],
            "difficulty": topic["difficulty"],
            "level": level
        }
    
    def get_code_example(self, topic_id: str) -> Dict:
        """Get code example for a topic."""
        topic = self.get_topic_by_id(topic_id)
        if not topic:
            return {"error": "Topic not found"}
        
        return {
            "topic_name": topic["topic_name"],
            "code": topic["code_example"],
            "dependencies": ["numpy", "pandas", "scikit-learn", "matplotlib"],
            "how_to_run": [
                "Install dependencies: pip install numpy pandas scikit-learn matplotlib",
                "Copy the code to a Python file",
                "Run: python filename.py"
            ]
        }
    
    def get_audio_script(self, topic_id: str) -> Dict:
        """Get audio script for a topic."""
        topic = self.get_topic_by_id(topic_id)
        if not topic:
            return {"error": "Topic not found"}
        
        return {
            "topic_name": topic["topic_name"],
            "script": topic["audio_script"],
            "duration": "2 minutes",
            "key_takeaways": topic["key_concepts"][:3]
        }
    
    def get_visual_aids(self, topic_id: str) -> Dict:
        """Get visual learning content for a topic."""
        topic = self.get_topic_by_id(topic_id)
        if not topic:
            return {"error": "Topic not found"}
        
        return {
            "topic_name": topic["topic_name"],
            "visual_aids": topic["visual_aids"],
            "learning_path": topic["learning_path"]
        }
    
    def get_recommendations(self, topic_id: str) -> Dict:
        """Get prerequisites and next topic recommendations."""
        topic = self.get_topic_by_id(topic_id)
        if not topic:
            return {"error": "Topic not found"}
        
        # Get full details for recommended topics
        next_topics = []
        for next_id in topic.get("recommended_next_topics", []):
            next_topic = self.get_topic_by_id(next_id)
            if next_topic:
                next_topics.append({
                    "id": next_id,
                    "name": next_topic["topic_name"],
                    "difficulty": next_topic["difficulty"]
                })
        
        prereq_topics = []
        for prereq_id in topic.get("prerequisites", []):
            prereq_topic = self.get_topic_by_id(prereq_id)
            if prereq_topic:
                prereq_topics.append({
                    "id": prereq_id,
                    "name": prereq_topic["topic_name"],
                    "difficulty": prereq_topic["difficulty"]
                })
        
        return {
            "topic_name": topic["topic_name"],
            "prerequisites": prereq_topics,
            "recommended_next": next_topics
        }
    
    def search_topics(self, query: str) -> List[Dict]:
        """Search topics by name or content."""
        query = query.lower()
        results = []
        
        for topic in self.topics.values():
            if (query in topic["topic_name"].lower() or
                query in topic["overview"].lower() or
                any(query in kc.lower() for kc in topic["key_concepts"])):
                results.append({
                    "id": topic["id"],
                    "name": topic["topic_name"],
                    "difficulty": topic["difficulty"],
                    "overview": topic["overview"][:150] + "..."
                })
        
        return results


# Singleton instance
topic_service = TopicService()
