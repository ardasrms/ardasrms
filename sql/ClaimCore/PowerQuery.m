let
    Source = PostgreSQL.Database("localhost:5432", "portfolio"),
    Report = Source{[Schema="afs_claimcore", Item="report"]}[Data]
in
    Report
