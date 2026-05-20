import streamlit as st
import random
import time

st.set_page_config(page_title="Adaptive Protocol-Aware Firewall", layout="wide")

st.title("🧱 Adaptive Protocol-Aware Firewall Dashboard")

if st.button("Simulate Traffic"):
    for i in range(5):
        protocol = random.choice(["HTTP", "HTTPS", "TCP", "UDP", "ICMP"])
        src_ip = f"192.168.1.{random.randint(1,255)}"
        dest_ip = f"10.0.0.{random.randint(1,255)}"

        if protocol == "ICMP":
            result = f"🚫 BLOCKED by rule: Block ICMP"
        elif protocol in ["HTTP", "HTTPS", "TCP"]:
            result = f"✅ ALLOWED by rule: Allow Web Traffic"
        else:
            result = f"✅ ALLOWED (No matching rule)"

        st.write(f"Packet {i+1}: {protocol} from {src_ip} -> {dest_ip} | {result}")
        time.sleep(1)
