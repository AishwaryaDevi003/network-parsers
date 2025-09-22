import re

int_brief_output = """
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.1.1     YES manual up                    up
FastEthernet0/1        unassigned      YES unset administratively down down
"""

pattern = r"(\S+)\s+(\S+)\s+\S+\s+\S+\s+(.+?)\s+(up|down)"
matches = re.findall(pattern, int_brief_output)

final = []
for interface, ip, status, proto in matches:
    final.append({"Interface": interface, "IP": ip, "Status": status.strip(), "Protocol": proto})

print("Parsed show ip int brief:", final)
