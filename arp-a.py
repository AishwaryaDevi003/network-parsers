import re

arp_output = """
Internet Address      Physical Address      Type
192.168.1.1           00-14-22-01-23-45     dynamic
192.168.1.100         00-16-17-1a-22-b3     dynamic
"""

pattern = r"(\d+\.\d+\.\d+\.\d+)\s+([\w-]+)\s+(\w+)"
matches = re.findall(pattern, arp_output)

final = []
for ip, mac, typ in matches:
    final.append({"IP": ip, "MAC": mac, "Type": typ})

print("Parsed arp -a:", final)
