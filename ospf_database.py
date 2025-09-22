import re

ospf_db_output = """
            OSPF Router with ID (1.1.1.1) (Process ID 1)

                Router Link States (Area 0)

Link ID         ADV Router      Age  Seq#       Checksum Link count
2.2.2.2         1.1.1.1         600  0x80000002 0x009B   1
3.3.3.3         1.1.1.1         599  0x80000003 0x00A1   1
"""

pattern = r"(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\d+)"
matches = re.findall(pattern, ospf_db_output)

final = []
for link_id, adv_router, age, seq, checksum, count in matches:
    final.append({"LinkID": link_id,"ADV_Router": adv_router,"Age": age,"Seq": seq,"Checksum": checksum,"LinkCount": count})

print("Parsed show ip ospf database:", final)