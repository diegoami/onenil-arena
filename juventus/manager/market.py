def compare(role, prices=(3, 4, 5), ages=(0, 1)):
    market7(ages=ages, posts=[posts.index(role)], prices=prices, lists_too=False)
    options = []
    for i, c in enumerate(found):
        key("a" + "d" * i + "i")
        im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
        bars = [
            sum(im.getpixel((9 * j + 1, 16 * r + 1))[0] > 50 for j in range(21, 53))
            for r in range(1, 23)
        ]
        look = [0, 1, 2, 3, 4] if role == "goalkeeper" else [5, 7, 6, 9, 10, 12]
        values = [bars[k] for k in look]
        log("candidates", index=i, card=c, values=values, bars=bars)
        if min(values[:2]) >= 18:
            snap("candidate")
        options.append((min(values[:2]), i, c[:4], values))
        key("i")
    for item in sorted(options, reverse=True)[:8]:
        print(item)
