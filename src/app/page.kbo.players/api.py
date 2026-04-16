struct = wiz.model("portal/kbo/struct")

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def pitcher_leaders():
    try:
        result = struct.stats.pitcher_leaders(year=2026)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def hitter_leaders():
    try:
        result = struct.stats.hitter_leaders(year=2026)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def top_pitchers():
    sort_by = wiz.request.query("sort_by", "era")
    order = wiz.request.query("order", "ASC")
    try:
        rows = struct.stats.top_pitchers(year=2026, sort_by=sort_by, order=order, limit=10)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def top_hitters():
    sort_by = wiz.request.query("sort_by", "avg")
    order = wiz.request.query("order", "DESC")
    try:
        rows = struct.stats.top_hitters(year=2026, sort_by=sort_by, order=order, limit=10)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)
