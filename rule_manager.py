import json

def load_rules():
    with open("rules.json", "r") as f:
        return json.load(f)

def save_rules(rules):
    with open("rules.json", "w") as f:
        json.dump(rules, f, indent=4)

def add_rule(name, protocol, action, description):
    rules = load_rules()
    new_rule = {
        "rule_name": name,
        "protocol": protocol,
        "action": action,
        "description": description
    }
    rules.append(new_rule)
    save_rules(rules)
    print(f"✅ Added rule: {name}")
