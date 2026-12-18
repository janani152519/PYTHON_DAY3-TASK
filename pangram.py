s = "quotthequickbrownfoxjumpsoverthelazydogquot"
s = s.lower()
if set('abcdefghijklmnopqrstuvwxyz').issubset(set(s)):
    print("True")
else:
    print("False")