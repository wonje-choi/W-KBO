import peewee as pw
orm = wiz.model("portal/season/orm")
base = orm.base("kbo")

class Model(base):
    class Meta:
        db_table = "prediction"
    
    id = pw.CharField(max_length=32, primary_key=True)
    user_id = pw.CharField(max_length=32, index=True)
    user_name = pw.CharField(max_length=32, default="")
    game_id = pw.CharField(max_length=32, index=True)
    predicted_winner_id = pw.CharField(max_length=32, default="")
    bet_amount = pw.IntegerField(default=0)
    earned = pw.IntegerField(default=0)
    created = pw.CharField(max_length=32, default="")
    result = pw.CharField(max_length=16, default="pending")  # pending, correct, wrong
