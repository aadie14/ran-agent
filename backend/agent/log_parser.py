"""
Log Parser for RAN layer logs
Parses logs from different RAN layers (PHY, MAC, RLC, PDCP)
"""

import re
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class LogParser:
    """
    Parser for RAN layer logs
    Supports various log formats from OpenAirInterface-based systems
    """
    
    def __init__(self):
        """Initialize log parser with patterns"""
        self.layer_patterns = {
            'phy': [
                r'(?i)phy',
                r'(?i)physical',
                r'\[PHY\]',
                r'frequency|bandwidth|signal|noise|snr|sinr'
            ],
            'mac': [
                r'(?i)mac',
                r'\[MAC\]',
                r'scheduling|harq|transport|block|mcs'
            ],
            'rlc': [
                r'(?i)rlc',
                r'\[RLC\]',
                r'am|um|tm|sdu|pdu|retransmission'
            ],
            'pdcp': [
                r'(?i)pdcp',
                r'\[PDCP\]',
                r'sequence|encryption|integrity|header'
            ]
        }
        
        self.error_patterns = [
            r'(?i)error',
            r'(?i)err',
            r'(?i)fail',
            r'(?i)failure',
            r'(?i)exception',
            r'(?i)critical'
        ]
        
        self.warning_patterns = [
            r'(?i)warn',
            r'(?i)warning',
            r'(?i)alert',
            r'(?i)notice'
        ]
        
        # Common log formats
        self.timestamp_pattern = r'\d{4}-\d{2}-\d{2}[\sT]\d{2}:\d{2}:\d{2}(?:\.\d+)?'
        self.log_level_pattern = r'(?:\[?)(?:INFO|DEBUG|WARN|ERROR|TRACE|FATAL)(?:\]?)'
    
    def parse(self, logs: str, layer_filter: Optional[str] = None) -> Dict[str, Any]:
        """
        Parse log text into structured format
        
        Args:
            logs: Raw log text
            layer_filter: Filter by layer type (phy, mac, rlc, pdcp, or None for all)
        
        Returns:
            Dictionary with parsed log information
        """
        lines = logs.split('\n')
        
        parsed_logs = {
            'total_count': 0,
            'error_count': 0,
            'warning_count': 0,
            'layer_counts': {layer: 0 for layer in self.layer_patterns.keys()},
            'layers': {layer: [] for layer in self.layer_patterns.keys()},
            'errors': [],
            'warnings': [],
            'sample_logs': [],
            'layer': layer_filter or 'all'
        }
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            parsed_logs['total_count'] += 1
            
            # Check for errors
            if self._matches_patterns(line, self.error_patterns):
                parsed_logs['error_count'] += 1
                parsed_logs['errors'].append({
                    'line': len(parsed_logs['errors']) + 1,
                    'content': line[:200],  # Truncate long lines
                    'timestamp': self._extract_timestamp(line)
                })
            
            # Check for warnings
            if self._matches_patterns(line, self.warning_patterns):
                parsed_logs['warning_count'] += 1
                parsed_logs['warnings'].append({
                    'line': len(parsed_logs['warnings']) + 1,
                    'content': line[:200],
                    'timestamp': self._extract_timestamp(line)
                })
            
            # Classify by layer
            for layer, patterns in self.layer_patterns.items():
                if self._matches_patterns(line, patterns):
                    parsed_logs['layer_counts'][layer] += 1
                    
                    if layer_filter is None or layer_filter == layer or layer_filter == 'all':
                        parsed_logs['layers'][layer].append({
                            'content': line[:200],
                            'timestamp': self._extract_timestamp(line),
                            'has_error': self._matches_patterns(line, self.error_patterns),
                            'has_warning': self._matches_patterns(line, self.warning_patterns)
                        })
                    
                    break  # Only assign to first matching layer
            
            # Store sample logs
            if len(parsed_logs['sample_logs']) < 100:
                parsed_logs['sample_logs'].append(line[:200])
        
        return parsed_logs
    
    def _matches_patterns(self, text: str, patterns: List[str]) -> bool:
        """Check if text matches any pattern in the list"""
        for pattern in patterns:
            if re.search(pattern, text):
                return True
        return False
    
    def _extract_timestamp(self, line: str) -> Optional[str]:
        """Extract timestamp from log line"""
        match = re.search(self.timestamp_pattern, line)
        if match:
            return match.group(0)
        return None
    
    def extract_metrics(self, logs: str) -> Dict[str, Any]:
        """
        Extract performance metrics from logs
        
        Args:
            logs: Raw log text
        
        Returns:
            Dictionary with extracted metrics
        """
        metrics = {
            'throughput': self._extract_throughput(logs),
            'latency': self._extract_latency(logs),
            'packet_loss': self._extract_packet_loss(logs),
            'connection_count': self._extract_connection_count(logs),
            'signal_quality': self._extract_signal_quality(logs)
        }
        
        return metrics
    
    def _extract_throughput(self, logs: str) -> Optional[float]:
        """Extract throughput values (Mbps, Gbps)"""
        patterns = [
            r'throughput[:\s]+(\d+\.?\d*)\s*(?:Mbps|Gbps|mbps|gbps)',
            r'(\d+\.?\d*)\s*(?:Mbps|Gbps|mbps|gbps)',
            r'rate[:\s]+(\d+\.?\d*)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, logs, re.IGNORECASE)
            if matches:
                try:
                    values = [float(m) for m in matches]
                    return sum(values) / len(values)  # Average
                except ValueError:
                    continue
        return None
    
    def _extract_latency(self, logs: str) -> Optional[float]:
        """Extract latency values (ms, us)"""
        patterns = [
            r'latency[:\s]+(\d+\.?\d*)\s*(?:ms|us|µs)',
            r'(\d+\.?\d*)\s*(?:ms|us|µs)',
            r'delay[:\s]+(\d+\.?\d*)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, logs, re.IGNORECASE)
            if matches:
                try:
                    values = [float(m) for m in matches]
                    return sum(values) / len(values)
                except ValueError:
                    continue
        return None
    
    def _extract_packet_loss(self, logs: str) -> Optional[float]:
        """Extract packet loss percentage"""
        pattern = r'(?:packet\s*)?loss[:\s]+(\d+\.?\d*)%?'
        matches = re.findall(pattern, logs, re.IGNORECASE)
        if matches:
            try:
                values = [float(m) for m in matches]
                return sum(values) / len(values)
            except ValueError:
                pass
        return None
    
    def _extract_connection_count(self, logs: str) -> Optional[int]:
        """Extract number of connections/UEs"""
        patterns = [
            r'(\d+)\s*(?:ue|ues|connection|connections)',
            r'connected[:\s]+(\d+)',
            r'active[:\s]+(\d+)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, logs, re.IGNORECASE)
            if matches:
                try:
                    return max([int(m) for m in matches])
                except ValueError:
                    continue
        return None
    
    def _extract_signal_quality(self, logs: str) -> Optional[float]:
        """Extract signal quality metrics (SNR, SINR, RSRP)"""
        patterns = [
            r'(?:snr|sinr|rsrp)[:\s]+(-?\d+\.?\d*)',
            r'signal[:\s]+(-?\d+\.?\d*)',
            r'quality[:\s]+(\d+\.?\d*)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, logs, re.IGNORECASE)
            if matches:
                try:
                    values = [float(m) for m in matches]
                    return sum(values) / len(values)
                except ValueError:
                    continue
        return None

