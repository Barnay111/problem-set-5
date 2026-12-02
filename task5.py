import re

with open("mailbox.txt", "r", encoding="utf-8") as file:
    content = file.read()

confidences = re.findall(r"^X-DSPAM-Confidence:\s*([0-9.]+)", content, re.MULTILINE)

result_lines = [f"Найдено значений X-DSPAM-Confidence: {len(confidences)}"] + confidences
output_text = "\n".join(result_lines)

print(output_text)
with open("output.txt", "w", encoding="utf-8") as out:
    out.write(output_text + "\n")