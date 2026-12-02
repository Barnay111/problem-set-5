import re

with open("mailbox.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

ips = []
for line in lines:
    if line.startswith("Received:"):
        found = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)
        ips.extend(found)

result_lines = [f"Найдено IP-адресов: {len(ips)}"] + ips
output_text = "\n".join(result_lines)

print(output_text)
with open("output.txt", "w", encoding="utf-8") as out:
    out.write(output_text + "\n")