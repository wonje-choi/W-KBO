class Struct:
    def __init__(self):
        self.orm = wiz.model("portal/season/orm")
        self.session = wiz.model("portal/season/session").use()

        self._Team = wiz.model("portal/kbo/struct/team")
        self._Game = wiz.model("portal/kbo/struct/game")
        self._Stats = wiz.model("portal/kbo/struct/stats")
        self._Community = wiz.model("portal/kbo/struct/community")
        self._Predictor = wiz.model("portal/kbo/struct/predictor")
        self._MatchPredictor = wiz.model("portal/kbo/struct/match_predictor")
        self._Point = wiz.model("portal/kbo/struct/point")
        self._KboScraper = wiz.model("portal/kbo/struct/kbo_scraper")

        self._init_tables()

    def _init_tables(self):
        tables = ["team", "player", "game", "team_season", "pitcher_stat", "hitter_stat", "community_post", "community_comment", "prediction", "user_point", "point_log"]
        for name in tables:
            try:
                db = self.orm.use(name, module="kbo")
                db.orm.create_table(safe=True)
            except Exception:
                pass

    def db(self, name):
        return self.orm.use(name, module="kbo")

    def getUserId(self):
        return self.session.get("id", "")

    def getUserName(self):
        return self.session.get("name", "")

    def isAdmin(self):
        return self.session.get("role") == "admin"

    @property
    def team(self):
        return self._Team(self)

    @property
    def game(self):
        return self._Game(self)

    @property
    def stats(self):
        return self._Stats(self)

    @property
    def community(self):
        return self._Community(self)

    @property
    def predictor(self):
        return self._Predictor(self)

    @property
    def match_predictor(self):
        return self._MatchPredictor(self)

    @property
    def point(self):
        return self._Point(self)

    @property
    def scraper(self):
        return self._KboScraper(self)

Model = Struct()
