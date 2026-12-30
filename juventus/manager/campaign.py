"""Load in the supervised run.py console with exec((src/'campaign.py').read_text())."""


def market7(ages=(0, 1), posts=(0, 1, 2, 12, 13), prices=(0, 1), lists_too=True):
    if lists_too:
        markets()
    go(4)
    want = set(prices) | {8 + j for j in posts} | {22 + j for j in ages}
    cells = (
        [z[i][25] for i in range(5, 20, 2)]
        + [z[i][48] for i in range(5, 19)]
        + [z[i][60] for i in range(5, 16, 2)]
    )
    assert set(cells) <= {"√", "x"}, cells
    filters([i for i, c in enumerate(cells) if (c == "√") != (i in want)])
    globals()["found"] = []
    search()


def cycle(end):
    while n <= end and screen == "Main":
        print("START", n, Z[0][:36], Z[13][:19], flush=True)
        go(6)
        snap("table")
        back()
        if n % 4 == 1:
            market7()
            back()
        before = n
        if prepare():
            key("e")
            watch()
        else:
            start()
            finish()
        assert n == before + 1
        print("DONE", n - 1, ft, Z[0][:45], len(L), flush=True)


def renew():
    name = z[1][2:18].strip()
    p = person(name)
    if p["retiring"] or p["deal"] == "listed":
        note(
            "No extension for " + name,
            "Retiring or already listed. Preserve the replacement budget.",
        )
        key("n")
    else:
        years = 1 if p["age"] >= 32 else 2 if p["age"] >= 28 else 3
        note(
            "Renew " + name,
            "Keep current cover for "
            + str(years)
            + " years. Inspect response and fee.",
        )
        key("y")
        step("a" + "r" * (years - 1))
        snap("terms")
        step("eeeee")
        snap("decision")
        if "ACCEPTED" not in z[-1]:
            return
        key("s")
    finish()
