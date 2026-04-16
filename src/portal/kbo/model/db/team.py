import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "team"
    
    id = pw.CharField(max_length=32, primary_key=True)
    name = pw.CharField(max_length=32)
    short_name = pw.CharField(max_length=10)
    logo_url = pw.TextField(default="")
    home_stadium = pw.CharField(max_length=64, default="")
    founded_year = pw.IntegerField(default=0)
    league = pw.CharField(max_length=16, default="KBO")
    color = pw.CharField(max_length=16, default="#000000")
