let
    Source = PostgreSQL.Database("localhost:5432", "portfolio"),
    Report = Source{[Schema="afs_servicedeskpro", Item="report"]}[Data]
in
    Report
