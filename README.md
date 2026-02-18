# Fashion Data Lake Pipeline

##  Project Overview 
This repository contains a specialized data engineering pipeline designed to process high-volume fashion event streams. It demonstrates a "best-practice" approach to transitioning raw, unstructured JSON data into a secured, optimized Data Lake environment. 

## Tech Stack 
- **Processing Engine:** Apache Spark (PySpark)
- **Primary Language:** Python
- **Data Storage:** Parquet (Optimized Columnar Format)
- **Methodology:** Schema Enforcement & Test-Driven Development (TDD) principles

## Modular Architecture 
To ensure scalability and maintainability, the project is divided into dedicated modules:
1. **`data_generator.py`**: Simulates real-time clickstream events (product views, cart additions, and purchases).
2. **`schema.py`**: Defines the "Data Contract" to ensure metadata management and structural integrity.
3. **`transform.py`**: The core processing engine that handles: - **GDPR Compliance**: Implementing SHA-256 hashing for PII (Personally Identifiable Information). - **Data Compaction**: Converting raw JSON into Parquet for efficient storage and query performance.
  
## Security & Compliance 
As per European data privacy standards, this pipeline ensures that sensitive user identifiers are obfuscated at the ingestion layer. This "Privacy by Design" approach aligns with enterprise-level security requirements for large-scale data platforms. 

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Generate mock data: `python data_generator.py`
3. Execute transformation: `python transform.py`
