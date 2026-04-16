import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "pitcher_stat"
    
    id = pw.CharField(max_length=32, primary_key=True)
    player_id = pw.CharField(max_length=32, index=True)
    team_id = pw.CharField(max_length=32, index=True)
    year = pw.IntegerField(index=True)
    era = pw.FloatField(default=0.0)
    wins = pw.IntegerField(default=0)
    losses = pw.IntegerField(default=0)
    saves = pw.IntegerField(default=0)
    holds = pw.IntegerField(default=0)
    innings = pw.CharField(max_length=16, default="0")   # 이닝 (분수 포함: "17 2/3")
    strikeouts = pw.IntegerField(default=0)
    whip = pw.FloatField(default=0.0)
    war = pw.FloatField(default=0.0)
    games = pw.IntegerField(default=0)
    fip = pw.FloatField(default=0.0)
    qs = pw.IntegerField(default=0)
    hit_batters = pw.IntegerField(default=0)
