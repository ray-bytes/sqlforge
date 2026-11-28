# SQLForge

Production-grade SQL modelling workflow built using dbt, DuckDB,
Python, and automated validation tooling.

## Project Objective

Build a modular analytics engineering workflow with:

- Layered SQL modelling
- Automated data quality checks
- SQL validation
- Unit testing
- Model documentation
- Dependency-aware validation
- CI/CD

## Technology Stack

- Python
- dbt Core
- DuckDB
- SQL
- Pandas
- Pytest
- GitHub Actions

## Architecture

Raw Data
    ↓
DuckDB
    ↓
dbt Sources
    ↓
Base Models
    ↓
Application Models
    ↓
Presentation Models

## Project Status

Sprint 1: Foundation and first data pipeline