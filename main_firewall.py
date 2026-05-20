import json
from packet_generator import generate_packet

def load_rules():
    with open("rules.json", "r") as file:
        return json.load(file)

def check_packet(packet, rules):
    for rule in rules:
        if rule["protocol"] == packet["protocol"]:
            if rule["action"] == "BLOCK":
                return f"🚫 BLOCKED by rule: {rule['rule_name']}"
            elif rule["action"] == "ALLOW":
                return f"✅ ALLOWED by rule: {rule['rule_name']}"
    return "✅ ALLOWED (No matching rule)"

def simulate_firewall():
    rules = load_rules()
    for i in range(5):  # simulate 5 packets
        packet = generate_packet()
        result = check_packet(packet, rules)
        print(f"Packet {i+1}: {packet['protocol']} from {packet['source_ip']} -> {packet['dest_ip']} | {result}")

if __name__ == "__main__":
    simulate_firewall()
