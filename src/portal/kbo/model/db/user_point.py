import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "user_point"
    
    user_id = pw.CharField(max_length=32, primary_key=True)
    points = pw.IntegerField(default=0)
    last_login_date = pw.CharField(max_length=16, default="")
