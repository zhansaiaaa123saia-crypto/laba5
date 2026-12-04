import re

# задание 4: доменные имена отправителей из поля "From:"
domains = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        m = re.search(r"^From: \S+@(\S+)", line)
        if m:
            domains.append(m.group(1))

with open("output.txt", "w", encoding="utf-8") as out:
    for d in domains:
        out.write(d + "\n")
        print(d)
print("Total:", len(domains))