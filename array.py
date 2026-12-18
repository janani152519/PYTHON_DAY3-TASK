n = 9
s = [4,3,2,7,8,2,3,1]
j = []
for i in range(1 , n):
    if i  not in s:
        j.append(i)
print(j)