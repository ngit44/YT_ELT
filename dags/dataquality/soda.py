from airflow.decorators import task


@task
def yt_elt_data_quality(schema):
    """Check that the warehouse layer contains videos with unique IDs."""
    import yaml
    from airflow.hooks.base import BaseHook
    from soda.scan import Scan

    if schema not in ("staging", "core"):
        raise ValueError(f"Unexpected schema: {schema}")

    db = BaseHook.get_connection("postgres_db_yt_elt")
    scan = Scan()
    scan.set_scan_definition_name(f"yt_elt_{schema}")
    scan.set_data_source_name("warehouse")
    scan.add_configuration_yaml_str(yaml.safe_dump({
        "data_source warehouse": {
            "type": "postgres",
            "host": db.host,
            "port": db.port or 5432,
            "username": db.login,
            "password": db.password,
            "database": "elt_db",
            "schema": schema,
        }
    }))
    scan.add_sodacl_yaml_str("""
checks for yt_api:
  - row_count > 0
  - missing_count("Video_ID") = 0
  - duplicate_count("Video_ID") = 0
""")
    if scan.execute() != 0:
        raise RuntimeError(scan.get_logs_text())
