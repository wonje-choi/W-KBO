import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "team_season"
    
    id = pw.CharField(max_length=32, primary_key=True)
    team_id = pw.CharField(max_length=32, index=True)
    year = pw.IntegerField(index=True)
    games = pw.IntegerField(default=0)
    wins = pw.IntegerField(default=0)
    losses = pw.IntegerField(default=0)
    draws = pw.IntegerField(default=0)
    win_rate = pw.FloatField(default=0.0)
    games_behind = pw.FloatField(default=0.0)
    streak = pw.CharField(max_length=16, default="")       # 예: "8승", "1패"
    rank = pw.IntegerField(default=0)
    avg = pw.FloatField(default=0.0)        # 팀 타율
    era = pw.FloatField(default=0.0)        # 팀 평균자책
    recent_10 = pw.CharField(max_length=32, default="")  # 최근 10경기 예: "9승-1패-0무"
