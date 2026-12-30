def refresh():
    body = (src / "run.py").read_text()
    exec(body[body.index("def plan(") :], globals())
    exec((src / "campaign.py").read_text(), globals())
    text = (src / "desktop.py").read_text()
    exec(text[text.index("def key(") : text.index("def show(")], globals())


refresh()
