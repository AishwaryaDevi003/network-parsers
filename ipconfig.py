import re
ipconfig_output = """
Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . :
   IPv4 Address. . . . . . . . . . . : 192.168.1.100
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
"""

pattern = r"IPv4 Address.*:\s+(\S+)|Subnet Mask.*:\s+(\S+)|Default Gateway.*:\s+(\S+)"
matches = re.findall(pattern, ipconfig_output)
result = {}
for m in matches:
    if m[0]:
        result["IPv4 Address"] = m[0]
    if m[1]:
        result["Subnet Mask"] = m[1]
    if m[2]:
        result["Default Gateway"] = m[2]

print("Parsed ipconfig output:", result)
