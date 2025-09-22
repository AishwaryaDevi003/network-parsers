import re

rip_output = """
R    10.0.0.0/8 [120/1] via 192.168.1.2, 00:00:12, FastEthernet0/0
R    172.16.0.0/16 [120/2] via 192.168.1.3, 00:00:22, FastEthernet0/1
"""

pattern = r"\w+\s+(\d+\.\d+\.\d+\.\d+/\d+).*via\s+(\d+\.\d+\.\d+\.\d+)"
matches = re.findall(pattern, rip_output)

final = []
for network, next_hop in matches:
    final.append({"Network": network, "NextHop": next_hop})

print("Parsed show ip route rip:", final)
