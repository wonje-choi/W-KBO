struct = wiz.model("portal/kbo/struct")
_DataCollector = wiz.model("portal/kbo/struct/data_collector")
dc = _DataCollector(struct)

segment = wiz.request.match("/kbo/api/seed/<action>")

if segment is not None and segment.action == "run":
    try:
        dc.seed_all()
    except Exception as e:
        wiz.response.status(500, message=str(e))
    wiz.response.status(200, message="Data seed completed successfully")

wiz.response.status(200, message="KBO Seed API. Use /kbo/api/seed/run to seed data.")
