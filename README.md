# data-cleaning-
Cleaned messy dataset - removed duplicates, standardized dates and gender
## Cleaning Steps
- Removed duplicate rows
- Removed extra spaces and standardized Gender to Male / Female
- Standardized Date format to DD-MM-YYYY
- Filled missing Age for ID 6 as 30
- Corrected wrong value for ID 13: 38, 23
- Saved cleaned data as cleaned_data.csv

## Environment Setup

- Python 3.11+
- DuckDB
- Pandas
- Pandera
- PyArrow

### Installation

Create virtual environment:
py -3.11 -m venv .venv

Activate environment:
.\.venv\Scripts\Activate.ps1

Install dependencies:
pip install -r Requirements.txt

Verify installation:
python -c "import duckdb, pandas, pandera, pyarrow; print('SUCCESS')"
