# F1 Data Pipeline

This repository contains Jupyter notebooks for building a data pipeline around Formula 1 (F1) racing data. The workspace is organized into multiple folders that correspond to bronze, silver, and gold layers of data processing, along with supporting utilities and configuration files.

## Repository Structure

- `notebooks/` - Jupyter notebooks for data pipeline orchestration.
  - `dev/` - development utilities for working with Azure Databricks and ADLS.
    - `access_adls_using_service_principal.ipynb` - accessing ADLS with service principal.
    - `mount_adls_using_service_principal.ipynb` - mounting ADLS in Databricks.
    - `dbutils.ipynb` - Databricks utilities reference.
    - `secret scope overview.ipynb` - secret scopes documentation.
  - `f1-bronze/` - bronze layer notebooks for initializing raw tables.
    - `01. create_bronze_tables.ipynb` - create bronze layer tables from raw data.
  - `f1-silver/` - silver layer ingestion notebooks for various F1 data entities.
    - `01. create silver db.ipynb` - initialize silver database.
    - `02. ingest circuits data.ipynb`
    - `03. ingest constructors data.ipynb`
    - `04. ingest drivers data.ipynb`
    - `05. ingest laps data.ipynb`
    - `06. ingest pitstops data.ipynb`
    - `07. ingest qualifying data.ipynb`
    - `08. ingest races data.ipynb`
    - `09. ingest results data.ipynb`
  - `f1-gold/` - gold layer transformation and reporting notebooks.
    - `01. create gold db.ipynb` - initialize gold database.
    - `02. race results.ipynb` - race results transformations.
  - `includes/` - shared notebook modules and configuration.
    - `common_functions.ipynb` - reusable functions for the pipeline.
    - `configuration.ipynb` - configuration and setup.
    - `mount adls.ipynb` - ADLS mounting utilities.

## Getting Started

1. **Prerequisites**: Jupyter environment with PySpark and Azure Data Lake Storage connectivity.
2. **Configuration**: Update connection strings and mount paths in `notebooks/includes/configuration.ipynb` as needed.
3. **Execution**: Open notebooks in Jupyter or VS Code and run cells sequentially:
   - Start with bronze layer notebooks to create base tables.
   - Run silver layer ingestion notebooks for data transformation.
   - Execute gold layer notebooks for final reporting structures.
4. **Development**: Use notebooks in `notebooks/dev/` for prototyping and troubleshooting.


## Notes

- The pipeline is designed for Azure Databricks and ADLS environments; adjust paths in configuration notebooks as needed.
- Notebooks use shared utilities from `notebooks/includes/` for consistency.

## License

This project is for demonstration/educational purposes. Modify and extend as needed.