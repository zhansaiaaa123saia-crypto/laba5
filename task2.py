import re

# задание 2: номера ревизий из поля "Details:"
revisions = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        m = re.search(r"^Details:.*\brev=(\d+)", line)
        if m:
            revisions.append(m.group(1))

with open("output.txt", "w", encoding="utf-8") as out:
    for r in revisions:
        out.write(r + "\n")
        print(r)
print("Total:", len(revisions))