facts = {
    "American(Robert)",
    "Missile(T1)",
    "Owns(A,T1)",
    "Enemy(A,America)"
}

rules = [
    ({"Missile(T1)"}, "Weapon(T1)"),

    ({"Missile(T1)", "Owns(A,T1)"},
     "Sells(Robert,T1,A)"),

    ({"Enemy(A,America)"}, "Hostile(A)"),

    ({"American(Robert)", "Weapon(T1)",
      "Sells(Robert,T1,A)", "Hostile(A)"},
     "Criminal(Robert)")
]

query = "Criminal(Robert)"

print("Initial Facts:")
for fact in sorted(facts):
    print(fact)

print("\nForward Chaining:")

changed = True

while changed:
    changed = False

    for conditions, conclusion in rules:
        if conditions.issubset(facts) and conclusion not in facts:
            facts.add(conclusion)
            print("Derived:", conclusion)
            changed = True

print("\nQuery:", query)

if query in facts:
    print("Result: Proved")
else:
    print("Result: Not Proved")
