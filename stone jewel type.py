jewel = input().lower()
stones = input().lower()
count = 0
for i in stones:
    if i in jewel:
        count += 1
print("NUMBER OF STONES THAT ARE JEWELS:", count)