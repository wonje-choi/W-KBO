struct = wiz.model("portal/kbo/struct")

def teams():
    try:
        rows = struct.team.list()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, rows)

def team_info():
    team_id = wiz.request.query("team_id", True)
    try:
        team = struct.team.get(team_id)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    if not team:
        wiz.response.status(404, message="팀을 찾을 수 없습니다.")
    wiz.response.status(200, team)

def team_season():
    team_id = wiz.request.query("team_id", True)
    year = int(wiz.request.query("year", 2026))
    try:
        season = struct.team.get_season(team_id, year)
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, season)

def top_players():
    team_id = wiz.request.query("team_id", True)
    try:
        pitcher_stats = struct.stats.top_pitchers(year=2026, sort_by="war", order="DESC", limit=50)
        hitter_stats = struct.stats.top_hitters(year=2026, sort_by="war", order="DESC", limit=50)
        team_pitchers = [dict(p, position="P") for p in pitcher_stats if p.get("team_id") == team_id]
        team_hitters = [dict(h, position="H") for h in hitter_stats if h.get("team_id") == team_id]
        combined = team_pitchers + team_hitters
        combined.sort(key=lambda x: float(x.get("war", 0)), reverse=True)
        result = combined[:5]
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def recent_games():
    team_id = wiz.request.query("team_id", True)
    try:
        all_games = struct.game.by_date_range("2026-01-01", "2026-12-31")
        team_games = [g for g in all_games if g.get("home_team_id") == team_id or g.get("away_team_id") == team_id]
        team_games.sort(key=lambda x: x.get("date", ""), reverse=True)
        result = team_games[:10]
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, result)

def history():
    team_id = wiz.request.query("team_id", True)
    try:
        ranks = []
        for year in range(2016, 2027):
            season = struct.team.get_season(team_id, year)
            if season:
                ranks.append(dict(
                    year=year,
                    rank=season.get("rank", 0),
                    wins=season.get("wins", 0),
                    losses=season.get("losses", 0),
                    win_rate=season.get("win_rate", ".000")
                ))
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, ranks)
