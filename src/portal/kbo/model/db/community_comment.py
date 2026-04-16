import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "community_comment"
    
    id = pw.CharField(max_length=32, primary_key=True)
    post_id = pw.CharField(max_length=32, index=True)
    author_id = pw.CharField(max_length=32, index=True)
    author_name = pw.CharField(max_length=32, default="")
    content = pw.TextField(default="")
    created = pw.CharField(max_length=32, default="")
    status = pw.CharField(max_length=16, default="active")  # active, deleted
