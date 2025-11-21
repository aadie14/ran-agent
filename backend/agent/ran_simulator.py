"""
RAN Network Simulator
Generates synthetic RAN logs and metric data for testing and visualization.
"""

import random
import datetime
from typing import Dict, Any, List

class RANSimulator:
    def run_simulation(self, duration_seconds: int = 20) -> Dict[str, Any]:
        """
        Generates synthetic logs and time-series data.
        """
        logs = []
        timestamps = []
        throughput_data = []
        snr_data = []
        
        base_time = datetime.datetime.now()
        
        # Simulation state
        current_throughput = 100.0
        current_snr = 20.0
        
        for i in range(duration_seconds):
            # 1. Advance time
            step_time = base_time + datetime.timedelta(seconds=i)
            time_str = step_time.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
            timestamps.append(step_time.strftime("%H:%M:%S"))
            
            # 2. Fluctuate metrics (Random Walk)
            current_throughput += random.uniform(-20, 20)
            current_throughput = max(0, min(1000, current_throughput)) # Clamp 0-1000 Mbps
            
            current_snr += random.uniform(-2, 2)
            current_snr = max(-10, min(40, current_snr)) # Clamp -10 to 40 dB
            
            throughput_data.append(round(current_throughput, 2))
            snr_data.append(round(current_snr, 2))
            
            # 3. Generate Log Lines based on conditions
            
            # PHY Layer Stats
            logs.append(f"[{time_str}] [PHY] [INFO] Throughput: {current_throughput:.2f} Mbps, SNR: {current_snr:.2f} dB")
            
            # MAC Layer Scheduling
            if i % 2 == 0:
                logs.append(f"[{time_str}] [MAC] [INFO] Scheduled UE {random.randint(1, 5)} on RB {random.randint(10, 50)}")
            
            # Inject Random Anomalies
            chance = random.random()
            if chance < 0.05:
                logs.append(f"[{time_str}] [PHY] [ERROR] CRC Failure detected on HARQ Process {random.randint(0, 7)}")
            elif chance < 0.10:
                logs.append(f"[{time_str}] [RLC] [WARN] Max retransmissions reached for Sequence {random.randint(1000, 9999)}")
            elif chance < 0.15 and current_snr < 5:
                 logs.append(f"[{time_str}] [RRC] [WARN] Weak Signal strength detected (A3 Event triggered)")

        return {
            "logs_text": "\n".join(logs),
            "chart_data": {
                "labels": timestamps,
                "throughput": throughput_data,
                "snr": snr_data
            }
        }