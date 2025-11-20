"""
Main RAN Log Analyzer Agent
Orchestrates log parsing and AI-powered insight generation
"""

import logging
from typing import Dict, Any
from datetime import datetime

# Import types for type hinting
from .llm_service import LLMService
from .log_parser import LogParser

logger = logging.getLogger(__name__)

class RANLogAnalyzer:
    def __init__(self, llm_service: LLMService, log_parser: LogParser):
        self.llm_service = llm_service
        self.log_parser = log_parser
    
    # FIXED: Defined as standard function (not async)
    def analyze(
        self,
        logs: str,
        layer_type: str = "all",
        analysis_type: str = "comprehensive"
    ) -> Dict[str, Any]:
        
        logger.info(f"Starting analysis: layer={layer_type}, type={analysis_type}")
        
        # In backend/agent/ran_log_analyzer.py

    def analyze(
        self,
        logs: str,
        layer_type: str = "all",
        analysis_type: str = "comprehensive",
        user_query: str = None  # <-- NEW ARGUMENT
    ) -> Dict[str, Any]:
        
        logger.info(f"Starting analysis: layer={layer_type}, query={user_query}")
        
        # Step 1: Parse logs (remains the same)
        parsed_logs = self.log_parser.parse(logs, layer_filter=layer_type if layer_type != "all" else None)
        
        # Step 2: Extract metrics (remains the same)
        metrics = self.log_parser.extract_metrics(logs)
        parsed_logs['metrics'] = metrics
        
        # Step 3: Generate AI insights
        try:
            # Pass the query to the LLM service
            insights = self.llm_service.analyze_logs_structured(parsed_logs, user_query) # <-- PASS IT HERE
        except Exception as e:
            # ... error handling remains the same ...
            logger.error(f"Error generating insights: {e}")
            insights = {"raw_analysis": "AI Generation Failed", "key_findings": [], "recommendations": [], "anomalies": [], "performance_metrics": {}}

        # ... rest of the method remains the same ...
        
        # Step 4: Create summary
        summary = self._create_summary(parsed_logs, insights, metrics)
        
        # Step 5: Combine results
        result = {
            "insights": insights,
            "summary": summary,
            "parsed_data": {
                "total_logs": parsed_logs['total_count'],
                "errors": parsed_logs['error_count'],
                "warnings": parsed_logs['warning_count'],
                "layer_distribution": parsed_logs['layer_counts'],
                "metrics": metrics
            },
            "log_count": parsed_logs['total_count'],
            "analysis_type": analysis_type,
            "layer_type": layer_type,
            "timestamp": datetime.now().isoformat()
        }
        
        return result
    
    def _create_summary(self, parsed_logs, insights, metrics):
        total = parsed_logs['total_count']
        errors = parsed_logs['error_count']
        summary_parts = [f"Analyzed {total} log entries."]
        
        if errors > 0:
            error_rate = (errors / max(total, 1)) * 100
            summary_parts.append(f"Found {errors} errors ({error_rate:.1f}%).")
        
        if metrics.get('throughput'):
            summary_parts.append(f"Throughput: {metrics['throughput']:.2f} Mbps.")
            
        return " ".join(summary_parts)
    
    def get_sample_logs(self) -> str:
        return """[2024-01-15 10:30:15.123] [PHY] [INFO] Initializing physical layer
[2024-01-15 10:30:17.100] [PHY] [ERROR] CRC failure detected on TB 1234
[2024-01-15 10:30:17.500] [PHY] [INFO] Throughput: 450 Mbps, Latency: 2.3 ms"""