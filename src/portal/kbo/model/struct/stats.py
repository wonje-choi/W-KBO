class Stats:
    def __init__(self, struct):
        self.struct = struct
        self.pitcher_db = struct.db("pitcher_stat")
        self.hitter_db = struct.db("hitter_stat")
        self.player_db = struct.db("player")

    def top_pitchers(self, year=2026, sort_by="era", order="ASC", limit=10):
        rows = self.pitcher_db.rows(year=year, orderby=sort_by, order=order, dump=limit)
        for r in rows:
            try:
                player = self.player_db.get(id=r["player_id"])
                r["player_name"] = player["name"]
                r["team_short"] = player.get("team_id", "")
            except Exception:
                r["player_name"] = ""
                r["team_short"] = ""
        return rows

    def top_hitters(self, year=2026, sort_by="avg", order="DESC", limit=10):
        rows = self.hitter_db.rows(year=year, orderby=sort_by, order=order, dump=limit)
        for r in rows:
            try:
                player = self.player_db.get(id=r["player_id"])
                r["player_name"] = player["name"]
                r["team_short"] = player.get("team_id", "")
            except Exception:
                r["player_name"] = ""
                r["team_short"] = ""
        return rows

    def pitcher_leaders(self, year=2026):
        categories = {
            "wins": {"sort": "wins", "order": "DESC", "label": "다승"},
            "era": {"sort": "era", "order": "ASC", "label": "평균자책"},
            "strikeouts": {"sort": "strikeouts", "order": "DESC", "label": "탈삼진"},
            "saves": {"sort": "saves", "order": "DESC", "label": "세이브"},
            "holds": {"sort": "holds", "order": "DESC", "label": "홀드"},
            "whip": {"sort": "whip", "order": "ASC", "label": "WHIP"},
            "war": {"sort": "war", "order": "DESC", "label": "투수 WAR"},
        }
        leaders = {}
        for key, cfg in categories.items():
            rows = self.top_pitchers(year=year, sort_by=cfg["sort"], order=cfg["order"], limit=5)
            leaders[key] = {"label": cfg["label"], "players": rows}
        return leaders

    def hitter_leaders(self, year=2026):
        categories = {
            "avg": {"sort": "avg", "order": "DESC", "label": "타율"},
            "rbis": {"sort": "rbis", "order": "DESC", "label": "타점"},
            "home_runs": {"sort": "home_runs", "order": "DESC", "label": "홈런"},
            "stolen_bases": {"sort": "stolen_bases", "order": "DESC", "label": "도루"},
            "ops": {"sort": "ops", "order": "DESC", "label": "OPS"},
            "wrc_plus": {"sort": "wrc_plus", "order": "DESC", "label": "wRC+"},
            "war": {"sort": "war", "order": "DESC", "label": "타자 WAR"},
        }
        leaders = {}
        for key, cfg in categories.items():
            rows = self.top_hitters(year=year, sort_by=cfg["sort"], order=cfg["order"], limit=5)
            leaders[key] = {"label": cfg["label"], "players": rows}
        return leaders

Model = Stats
