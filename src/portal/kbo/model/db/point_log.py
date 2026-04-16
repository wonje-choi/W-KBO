import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "point_log"
    
    id = pw.CharField(max_length=32, primary_key=True)
    user_id = pw.CharField(max_length=32, index=True)
    amount = pw.IntegerField(default=0)
    reason = pw.CharField(max_length=64, default="")
    created = pw.CharField(max_length=32, default="")
