a = [1, 2, 3, 2, 1]
s = set()
for i in a:
    if i in s:
        print("REPEATED ELEMENT:", i)
        break
    else:
        s.add(i)
if len(s) == len(a):
    print("NO REPEATED ELEMENTS")