import re

# задание 1: имена аккаунтов отправителей из поля "From:"
accounts = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        m = re.search(r"^From: (\S+)@", line)
        if m:
            accounts.append(m.group(1))

with open("output.txt", "w", encoding="utf-8") as out:
    for a in accounts:
        out.write(a + "\n")
        print(a)
print("Total:", len(accounts))