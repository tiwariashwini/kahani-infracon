from math import ceil

rows = []

def ask(text):
    return float(input(text + ": "))

def count(width, spacing):
    return ceil(width / spacing) + 1

def stirrup(a, b, d):
    return 2*(a+b) + 2*max(10*d, 75) - 12*d

def add(name, dia, nos, length):
    weight = dia*dia/162 * nos * length/1000
    rows.append((name, dia, nos, length, weight))

while True:
    m = input("\nfooting / column / beam / slab / end: ").lower()
    if m == "end":
        break
    if m not in ("footing", "column", "beam", "slab"):
        continue
    q = int(ask("Kitne same member"))
    c = ask("Cover")

    if m == "footing":
        L, B = ask("Length"), ask("Width")
        d, s = ask("Bar dia"), ask("Spacing")
        up = ask("End bend")
        bend = 4*d if up else 0
        add("Footing L bar", d, q*count(B-2*c, s), L-2*c+2*up-bend)
        add("Footing B bar", d, q*count(L-2*c, s), B-2*c+2*up-bend)

    elif m == "column":
        b, D, H = ask("Width"), ask("Depth"), ask("Height")
        n, d = int(ask("Main bar nos")), ask("Main dia")
        ft, lap = ask("Footing L bend"), ask("Lap (x d)")
        t, s = ask("Tie dia"), ask("Tie spacing")
        add("Column main", d, q*n, H+ft+lap*d-(2*d if ft else 0))
        add("Column tie", t, q*count(H, s), stirrup(b-2*c, D-2*c, t))

    elif m == "beam":
        S, w = ask("Clear span"), ask("Support width")
        b, D = ask("Width"), ask("Depth")
        for name in ("bottom", "top"):
            n, d = int(ask(name + " bar nos")), ask(name + " dia")
            add("Beam " + name, d, q*n, S+2*(w-c)+24*d-4*d)
        t, s = ask("Stirrup dia"), ask("Stirrup spacing")
        add("Stirrup", t, q*count(S-100, s), stirrup(b-2*c, D-2*c, t))

    elif m == "slab":
        x, y, w = ask("Short span"), ask("Long span"), ask("Support width")
        d, s = ask("Main dia"), ask("Main spacing")
        dd, sd = ask("Dist dia"), ask("Dist spacing")
        add("Slab main", d, q*count(y-s, s), x+2*w-2*c)
        add("Slab dist", dd, q*count(x-sd, sd), y+2*w-2*c)

print(f"\n{'Bar':<16}{'Dia':>5}{'Nos':>6}{'Length':>9}{'Kg':>9}")
for name, dia, nos, length, wt in rows:
    print(f"{name:<16}{dia:>5.0f}{nos:>6}{length:>9.0f}{wt:>9.2f}")
print("Total steel (kg):", round(sum(r[4] for r in rows), 2))