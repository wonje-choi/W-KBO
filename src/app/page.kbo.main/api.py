struct = wiz.model("portal/kbo/struct")

def games_by_date():
    date = wiz.request.query("date", "")
    if not date:
        import datetime
        date = datetime.date.today().strftime("%Y-%m-%d")
    try:
        games = struct.game.by_date(date)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, games)

def standings():
    try:
        rows = struct.team.season_standings(year=2026)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)
