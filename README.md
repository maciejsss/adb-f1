# F1 Data Pipeline

This repository contains a set of Python scripts and resources for building a data pipeline around Formula 1 (F1) racing data. The workspace is organized into multiple folders that correspond to bronze, silver, and gold layers of data processing, along with supporting utilities and configuration files.

## Repository Structure

- `img/` - images or visual assets (if any).
- `notebooks/` - Jupyter notebooks for experimentation and documentation.
- `dev/` - development scripts and utilities for working with Azure Databricks and ADLS.
  - `access_adls_using_service_principal.py` - example accessing ADLS with service principal.
  - `mount_adls_using_service_principal.py` - mounting ADLS in Databricks.
  - `dbutils.py` - helper functions for Databricks utilities.
  - `secret scope overview.py` - overview of secret scopes.
  - other helper scripts.
- `f1-bronze/` - bronze layer scripts for initializing raw tables.
  - `01. create_bronze_tables.py` - script to create bronze tables.
- `f1-silver/` - silver layer ingestion scripts for various F1 data entities.
  - `01. create silver db.py`
  - `02. ingest circuits data.py`
  - `03. ingest constructors data.py`
  - `04. ingest drivers data.py`
  - `05. ingest laps data.py`
  - `06. ingest pitstops data.py`
  - `07. ingest qualifying data.py`
  - `08. ingest races data.py`
  - `09. ingest results data.py`
- `f1-gold/` - gold layer transformation and reporting scripts.
  - `01. create gold db.py`
  - `02. race results.py`
- `includes/` - shared modules and configuration.
  - `common_functions.py` - reusable functions for the pipeline.
  - `configuration.py` - configuration settings.
  - `mount adls.py` - utilities for mounting ADLS.
- `source/` - raw data files used in ingestion.
  - `circuits.csv`, `races.csv`, etc.
  - subfolders for `lap_times` and `qualifying` split files.

## Getting Started

1. **Prerequisites**: Python environment with necessary dependencies (e.g., PySpark, Databricks utilities if applicable).
2. **Data**: Place your F1 CSV/JSON files in the `source/` directory or configure access to ADLS.
3. **Run Scripts**: Follow the layer order—start with bronze creation, ingest silver data, then run gold transformations.
4. **Development**: Use scripts in `dev/` and notebooks for experimentation and Azure Databricks setup.

## Notes

- The pipeline is designed for use with Azure Databricks and ADLS; adjust configuration in `includes/configuration.py` as needed.
- Scripts use common utilities located in `includes/common_functions.py`.

## License

This project is for demonstration/educational purposes. Modify and extend as needed.