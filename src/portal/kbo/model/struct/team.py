class Team:
    def __init__(self, struct):
        self.struct = struct
        self.db = struct.db("team")
        self.season_db = struct.db("team_season")

    def list(self):
        return self.db.rows(orderby="name", order="ASC", dump=100)

    def get(self, team_id):
        try:
            return self.db.get(id=team_id)
        except Exception:
            return None

    def get_by_short_name(self, short_name):
        try:
            return self.db.get(short_name=short_name)
        except Exception:
            return None

    def season_standings(self, year=2026):
        return self.season_db.rows(year=year, orderby="rank", order="ASC", dump=100)

    def get_season(self, team_id, year=2026):
        try:
            return self.season_db.get(team_id=team_id, year=year)
        except Exception:
            return None

Model = Team
