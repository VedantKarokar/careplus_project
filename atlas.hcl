data "external_schema" "sqlalchemy" {
    program = [
        "uv", "run",
        "atlas-provider-sqlalchemy",
        "--path", "./src/tickets_pipeline/db",
        "--dialect", "mysql"
    ]
}

env "sqlalchemy" {
    src = data.external_schema.sqlalchemy.url
    url = "mysql://root:kay0123@localhost:3306/careplus_support_db"
    dev = "docker://mysql/8/dev"
    migration {
        dir = "file://src/tickets_pipeline/db/migrations"
    }
    format {
        migrate {
            diff = "{{ sql . \"  \" }}"
        }
    }
}