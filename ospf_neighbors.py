import re

ospf_neighbors_output = """
Neighbor ID     Pri   State           Dead Time   Address         Interface
2.2.2.2           1   FULL/DR         00:00:33    192.168.1.2     FastEthernet0/0
3.3.3.3           1   FULL/BDR        00:00:36    192.168.1.3     FastEthernet0/1
"""

pattern = r"(\d+\.\d+\.\d+\.\d+)\s+(\d+)\s+(\S+/\S+)\s+(\S+)\s+(\d+\.\d+\.\d+\.\d+)\s+(\S+)"
matches = re.findall(pattern, ospf_neighbors_output)

final = []
for nbr_id, pri, state, dead, addr, iface in matches:
    final.append({"NeighborID": nbr_id,"Priority": pri,"State": state,"DeadTime": dead,"Address": addr,"Interface": iface})

print("Parsed show ip ospf neighbors:", final)
