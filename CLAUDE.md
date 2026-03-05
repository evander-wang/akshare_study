# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python learning/experimental project for exploring the [AkShare](https://akshare.akfamily.xyz/) library, which provides financial data APIs for Chinese markets including central bank interest rates, LPR (Loan Prime Rate), GDP data, and more.

## Environment Setup

The project uses Python 3 with a virtual environment at `./venv/`, or conda base environment for JupyterLab.

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux

# Install dependencies (using Tsinghua mirror for faster downloads in China)
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# Or use conda base environment for JupyterLab
conda activate base
jupyter lab
```

## Running the Code

```bash
# Quick start (runs setup + simple demo)
bash quickstart.sh

# Run full demo with optional CSV export
python akshare_demo.py          # Interactive - prompts to save
python akshare_demo.py --save   # Save data to CSV files
python akshare_demo.py --no-save

# Run simple demo only
python simple_demo.py
```

## Code Structure

- `akshare_demo.py` - Main module with `FinancialDataFetcher` class for fetching various financial data types
- `simple_demo.py` - Simplified demo scripts with basic examples
- `akshare_explore.ipynb` - Jupyter notebook for interactive data exploration
- `quickstart.sh` - One-command setup and run script

## Key AkShare APIs Used

| Function | Data |
|----------|------|
| `ak.macro_bank_china_interest_rate()` | China central bank interest rate decisions |
| `ak.macro_bank_usa_interest_rate()` | US Federal Reserve interest rate decisions |
| `ak.macro_china_lpr()` | China LPR (Loan Prime Rate) historical data |
| `ak.macro_china_gdp()` | China GDP quarterly data |
| `ak.rate_interbank()` | Shibor interbank rates |

## Data Export

Data can be exported to CSV using `--save` flag. Files are saved as `{data_type}.csv` with UTF-8-BOM encoding for Excel compatibility.

## Important Gotchas

### China Interest Rate Data
- `macro_bank_china_interest_rate()` only goes to 2019 (traditional benchmark rate, discontinued)
- For post-2019 China rates, use `macro_china_lpr()` - LPR is the core indicator after 2019 interest rate reform

### Pandas 3.0 Breaking Changes
- `fillna(method='ffill')` is deprecated - use `df.ffill()` directly instead

### Matplotlib Chinese Fonts
- Set `plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei']` and `plt.rcParams['axes.unicode_minus'] = False` for proper Chinese character display

## Commit Rules

- **Do NOT** include "Co-Authored-By: Claude" or similar auto-generated attribution in commit messages
