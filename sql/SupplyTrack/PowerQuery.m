let
    Source = PostgreSQL.Database("localhost:5432", "portfolio"),
    Report = Source{[Schema="afs_supplytrack", Item="report"]}[Data]
in
    Report
