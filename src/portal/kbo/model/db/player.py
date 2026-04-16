import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "player"
    
    id = pw.CharField(max_length=32, primary_key=True)
    team_id = pw.CharField(max_length=32, index=True)
    name = pw.CharField(max_length=32)
    number = pw.IntegerField(default=0)
    position = pw.CharField(max_length=16, default="")
    position_type = pw.CharField(max_length=4, default="")  # P: 투수, H: 타자
    birth_date = pw.CharField(max_length=16, default="")
    throws = pw.CharField(max_length=4, default="")  # 좌/우
    bats = pw.CharField(max_length=4, default="")    # 좌/우/양
    status = pw.CharField(max_length=16, default="active")  # active, injured, traded
    nationality = pw.CharField(max_length=16, default="KR")
