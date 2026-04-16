import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "hitter_stat"
    
    id = pw.CharField(max_length=32, primary_key=True)
    player_id = pw.CharField(max_length=32, index=True)
    team_id = pw.CharField(max_length=32, index=True)
    year = pw.IntegerField(index=True)
    avg = pw.FloatField(default=0.0)       # 타율
    obp = pw.FloatField(default=0.0)       # 출루율
    slg = pw.FloatField(default=0.0)       # 장타율
    ops = pw.FloatField(default=0.0)       # OPS
    home_runs = pw.IntegerField(default=0)
    rbis = pw.IntegerField(default=0)      # 타점
    hits = pw.IntegerField(default=0)      # 안타
    stolen_bases = pw.IntegerField(default=0) # 도루
    war = pw.FloatField(default=0.0)
    wrc_plus = pw.FloatField(default=0.0)  # wRC+
    games = pw.IntegerField(default=0)
    at_bats = pw.IntegerField(default=0)   # 타수
    doubles = pw.IntegerField(default=0)   # 2루타
    triples = pw.IntegerField(default=0)   # 3루타
