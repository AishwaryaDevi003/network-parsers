import re

mac_table_output = """
Vlan    Mac Address       Type        Ports
10      0001.42ff.abcd    DYNAMIC     Gi0/1
20      00e0.b0ff.1234    DYNAMIC     Gi0/2
"""

pattern = r"(\d+)\s+(\S+)\s+(\w+)\s+(\S+)"
matches = re.findall(pattern, mac_table_output, re.IGNORECASE)

final = []
for vlan, mac, typ, port in matches:
    final.append({"VLAN": vlan, "MAC": mac, "Type": typ, "Port": port})

print("Parsed MAC table:", final)
