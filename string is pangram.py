s = " AbcdefghJIKLmonpqrstUVWxyz"
s = s.lower()
if set('abcdefghijklmnopqrstuvwxyz').issubset(set(s)):
    print("Pangram")
else:
    print("Not Pangram")