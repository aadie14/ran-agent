"""
LLM Service - Ollama Integration
Connects to local Ollama instance for AI insights
"""

import logging
import requests
import json
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self, model_type: str = "ollama"):
        self.model_type = model_type
        # Default Ollama settings
        self.api_url = "http://localhost:11434/api/generate"
        
        # CHANGE THIS if you are using a different model (e.g., "phi3")
        self.model_name = "llama3.2" 
        
    def check_connection(self) -> bool:
        """Check if Ollama is running"""
        try:
            # Just check the version endpoint to see if it's alive
            response = requests.get("http://localhost:11434/")
            return response.status_code == 200
        except:
            return False

    def analyze_logs_structured(self, parsed_logs: Dict[str, Any], user_query: str = None) -> Dict[str, Any]:
        """
        Generate insights using Ollama with optional user query
        """
        # 1. Create the prompt with the user query
        prompt = self._create_prompt(parsed_logs, user_query)
        
        # 2. Call Ollama
        try:
            if self.check_connection():
                logger.info(f"Connecting to Ollama ({self.model_name})...")
                
                payload = {
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_ctx": 4096  # Context window size
                    }
                }
                
                response = requests.post(self.api_url, json=payload, timeout=60)
                
                if response.status_code == 200:
                    response_json = response.json()
                    raw_text = response_json.get("response", "")
                    return self._parse_ai_response(raw_text, parsed_logs)
                else:
                    logger.error(f"Ollama returned error: {response.status_code}")
            else:
                logger.warning("Ollama is not running. Using mock fallback.")
                
        except Exception as e:
            logger.error(f"AI Generation failed: {str(e)}. Using fallback.")

        # 3. Fallback if AI fails or is offline
        return self._get_mock_fallback(parsed_logs)

    def _create_prompt(self, parsed_logs: Dict[str, Any], user_query: str = None) -> str:
        """Create a prompt for the LLM"""
        # Extract sample logs for context
        sample_logs_text = "\n".join([log['content'] for log in parsed_logs.get('layers', {}).get(parsed_logs.get('layer', 'all'), [])[:25]])
        
        # Base context
        context = f"""
        You are an expert Telecom Engineer analyzing RAN (Radio Access Network) logs.
        
        METRICS:
        - Total Logs: {parsed_logs.get('total_count')}
        - Errors: {parsed_logs.get('error_count')}
        - Throughput: {parsed_logs.get('metrics', {}).get('throughput', 'N/A')}
        
        SAMPLE LOG LINES:
        {sample_logs_text}
        """

        # Dynamic Task based on user query
        if user_query:
            task = f"""
            USER QUESTION: "{user_query}"
            
            TASK:
            1. Answer the user's question specifically based on the logs provided.
            2. Provide technical evidence from the logs to support your answer.
            3. If the logs don't contain the answer, state that clearly.
            """
        else:
            task = """
            TASK:
            1. Identify Key Findings (errors, failures, handover events).
            2. List specific Recommendations.
            3. Detect Anomalies.
            """

        return f"{context}\n\n{task}\n\nKeep the response technical and concise."

    def _parse_ai_response(self, text: str, parsed_logs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse the free-text AI response into the structure the frontend expects.
        """
        return {
            "raw_analysis": text,
            "key_findings": ["AI Analysis Generated", f"analyzed {parsed_logs.get('total_count')} lines"],
            "recommendations": ["Review the detailed analysis above"],
            "anomalies": [],
            "performance_metrics": parsed_logs.get('metrics', {})
        }

    def _get_mock_fallback(self, parsed_logs: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback when AI is offline"""
        return {
            "raw_analysis": "⚠️ **AI Service Unavailable**\n\nEnsure Ollama is running (`ollama serve`). Showing basic statistical analysis instead.",
            "key_findings": [
                f"Processed {parsed_logs.get('total_count', 0)} log entries",
                f"Detected {parsed_logs.get('error_count', 0)} errors",
                "Ollama connection failed - check backend terminal"
            ],
            "recommendations": [
                "Start Ollama to enable AI insights",
                "Check log files for specific error codes"
            ],
            "anomalies": [],
            "performance_metrics": parsed_logs.get('metrics', {})
        }