import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "community_post"
    
    id = pw.CharField(max_length=32, primary_key=True)
    team_id = pw.CharField(max_length=32, default="", index=True)  # 빈 문자열이면 종합
    author_id = pw.CharField(max_length=32, index=True)
    author_name = pw.CharField(max_length=32, default="")
    title = pw.CharField(max_length=256, default="")
    content = pw.TextField(default="")
    views = pw.IntegerField(default=0)
    likes = pw.IntegerField(default=0)
    created = pw.CharField(max_length=32, default="")
    updated = pw.CharField(max_length=32, default="")
    status = pw.CharField(max_length=16, default="active")  # active, hidden, deleted
