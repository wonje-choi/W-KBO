struct = wiz.model("portal/kbo/struct")

def standings():
    year = int(wiz.request.query("year", 2026))
    try:
        rows = struct.team.season_standings(year=year)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def predictions():
    try:
        result = struct.predictor.championship_probability(current_year=2026)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)
