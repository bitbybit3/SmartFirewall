import random
import time

class FirewallEngine:
    def __init__(self):
        self.rules = [
            {"protocol": "ICMP", "action": "BLOCK", "reason": "Block ICMP"},
            {"protocol": "TCP", "action": "ALLOW", "reason": "Allow Web Traffic"},
            {"protocol": "HTTP", "action": "ALLOW", "reason": "Allow Web Traffic"},
            {"protocol": "HTTPS", "action": "ALLOW", "reason": "Allow Web Traffic"},
        ]
        self.logs = []

    def generate_packet(self):
        """Simulate random network traffic"""
        protocol = random.choice(["HTTP", "HTTPS", "TCP", "UDP", "ICMP"])
        src_ip = f"192.168.1.{random.randint(1,255)}"
        dest_ip = f"10.0.0.{random.randint(1,255)}"
        return {"protocol": protocol, "src": src_ip, "dest": dest_ip}

    def apply_rules(self, packet):
        """Decide if the packet should be blocked or allowed"""
        for rule in self.rules:
            if packet["protocol"] == rule["protocol"]:
                result = {
                    "packet": packet,
                    "status": "🚫 BLOCKED" if rule["action"] == "BLOCK" else "✅ ALLOWED",
                    "reason": rule["reason"]
                }
                self.logs.append(result)
                return result
        
        # Default action
        result = {"packet": packet, "status": "✅ ALLOWED", "reason": "No matching rule"}
        self.logs.append(result)
        return result
