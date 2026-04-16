class Game:
    def __init__(self, struct):
        self.struct = struct
        self.db = struct.db("game")

    def by_date(self, date):
        return self.db.rows(date=date, orderby="time", order="ASC", dump=100)

    def get(self, game_id):
        try:
            return self.db.get(id=game_id)
        except Exception:
            return None

    def today(self):
        import datetime
        today = datetime.date.today().strftime("%Y-%m-%d")
        return self.by_date(today)

    def by_date_range(self, start_date, end_date):
        rows = self.db.rows(orderby="date", order="ASC", dump=1000)
        return [r for r in rows if start_date <= r.get("date", "") <= end_date]

    def update_score(self, game_id, home_score, away_score, status="playing", inning=""):
        self.db.update(dict(home_score=home_score, away_score=away_score, status=status, inning=inning), id=game_id)

    def upcoming(self, limit=10):
        rows = self.db.rows(status="scheduled", orderby="date", order="ASC", dump=limit)
        return rows

Model = Game
