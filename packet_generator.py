import random

def generate_packet():
    protocols = ["TCP", "UDP", "ICMP", "HTTP", "HTTPS"]
    ports = [80, 443, 53, 25, 8080, None]

    packet = {
        "source_ip": f"192.168.1.{random.randint(1, 255)}",
        "dest_ip": f"10.0.0.{random.randint(1, 255)}",
        "protocol": random.choice(protocols),
        "port": random.choice(ports),
        "size": random.randint(64, 1500)
    }

    return packet
