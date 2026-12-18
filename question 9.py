A = {10, 20, 30, 40}
B = {30, 40, 50, 60} 
A.add(70)
print("ADD", A)
A.update([80, 90])
print("UPDATE", A)
print("NUMBER OF ELEMENTS IN A", len(A))
A.remove(20)
print("REMOVE", A)
try:
    A.remove(100)
except KeyError:
    print("Element not found")
print("DISCARD", A.discard(100))
print("BACKUP COPY OF A", A.copy())
A.pop()
print("POP", A)
print(f"UNION: {A | B}, INTERSECTION: {A & B}, DIFFERENCE: {A - B}, SYMMETRIC DIFFERENCE: {A ^ B}", "DISJOINT:", A.isdisjoint(B))
print(f"SUBSET: {A.issubset(B)}, SUPERSET: {A.issuperset(B)}")
print("CLEAR", A.clear())
print("AFTER CLEARING SET A LENGTH AND BACKUP COPY OF A is", len(A), A.copy())