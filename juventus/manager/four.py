from decisions import select as early


def four(pool, book, shape, friendly, reviews):
    if shape[0] != "4" and n < 34:
        return early(pool, book, shape, friendly, reviews)
    choices = [
        ("G", "Gundelach Peruzzi Rampulla Barnes"),
        (
            "C",
            "Paganin Kohler Carrera Bunce"
            if friendly or n == 28
            else "Kohler Paganin Carrera Bunce",
        ),
        ("C", "Ferrera Paganin Carrera Tacchinari"),
        ("B", "Torricelli Tacchinari Di_Livio"),
        ("b", "Miller Tacchinari Carrera Deschamps"),
        ("M", "Di_Livio Conte Sousa"),
        ("m", "Deschamps Sousa Conte"),
        ("Ç", "Conte Sousa Tognon"),
        ("F", "Baggio Sousa"),
        ("¢", "Ravanelli Fantini"),
        ("$", "Vialli Baggio Del_Piero Grabbi"),
    ]
    if shape == "433":
        choices[8] = ("$", "Vialli Del_Piero Grabbi")
    if shape == "352":
        choices[3:5] = [
            ("S", "Torricelli Paganin Tacchinari"),
            ("D", "Tacchinari Paganin Sousa"),
        ]
    choices.extend(
        [
            ("C", "Paganin Carrera Bunce Tacchinari"),
            ("G", "Peruzzi Rampulla Barnes"),
            ("$", "Vialli Del_Piero Grabbi Fantini Sousa"),
        ]
    )
    rests = 0
    picked = {}
    rows = []
    bench = []
    for i, (r, names) in enumerate(choices):
        names = [s.replace("_", " ") for s in names.split()]

        def priority(p):
            k = p["name"]
            h = book["history"].get(k, {})
            rank = names.index(k[2:]) if k[2:] in names else 6
            rotate = (
                rests < (3 if friendly else 1)
                and rank == 0
                and h.get("streak", 0) >= (2 if friendly else 6)
                and r not in "GC"
            )
            return (
                rank < 6 and p["energy"] not in tired,
                rank < 6,
                not rotate,
                -rank,
                role_code[p["role"]] == r,
                attributes(p, job[r]),
            )

        available = [
            p
            for p in pool
            if p["name"] not in picked
            and p["name"] not in bench
            and p["availability"] == "ok"
            and (p["role"] == "goalkeeper") == (r == "G")
            and p["deal"] != "on trial"
        ]
        if not available:
            available = [
                p
                for p in pool
                if p["name"] not in picked
                and p["name"] not in bench
                and p["availability"] == "ok"
                and (p["role"] == "goalkeeper") == (r == "G")
            ]
        options = sorted(available, key=priority, reverse=True)
        if (
            friendly
            and i in ((5, 9) if n >= 38 else (0, 5, 9))
            or i == 13
            and not friendly
            and book["match"] % 4 == 0
            and n < 38
        ):
            prospects = [
                p
                for p in options
                if p["age"] < 18
                and p["energy"] not in tired
                and role_code[p["role"]] in cover[r]
            ]
            if prospects:
                pick = min(
                    prospects,
                    key=lambda p: (
                        book["history"].get(p["name"], {}).get("apps", 0),
                        book["due"].get(p["name"], 999),
                        -p["age"],
                    ),
                )
                options.remove(pick)
                options.insert(0, pick)
                names = ["development turn", pick["name"]]
        k = options[0]["name"]
        if i >= 11:
            bench.append(k)
            continue
        if k[2:] != names[0]:
            rests += 1
        picked[k] = r
        rows.append(
            dict(
                role=r,
                chosen=k,
                reason="Fit and workload among " + ", ".join(names),
                options=[p["name"] for p in options[:4]],
            )
        )
    return picked, bench, rows


select = four
