import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "game"
    
    id = pw.CharField(max_length=32, primary_key=True)
    date = pw.CharField(max_length=16, index=True)        # YYYY-MM-DD
    time = pw.CharField(max_length=8, default="18:30")     # HH:MM
    home_team_id = pw.CharField(max_length=32, index=True)
    away_team_id = pw.CharField(max_length=32, index=True)
    home_score = pw.IntegerField(default=0)
    away_score = pw.IntegerField(default=0)
    status = pw.CharField(max_length=16, default="scheduled")  # scheduled, playing, finished, cancelled
    stadium = pw.CharField(max_length=64, default="")
    inning = pw.CharField(max_length=16, default="")       # 현재 이닝 정보
    home_pitcher = pw.CharField(max_length=32, default="")  # 선발투수 이름
    away_pitcher = pw.CharField(max_length=32, default="")
    year = pw.IntegerField(default=2026, index=True)
