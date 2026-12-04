import re

# задание 3: количество писем в файле mailbox.txt
emails = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        m = re.search(r"^From \S+", line)
        if m:
            emails.append(line.strip())

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(str(len(emails)) + "\n")
    print(len(emails))
print("Total:", len(emails))