# Open Health Research Toolkit

Open-source starter tools for clinical research, quality improvement, and health data analysis in resource-limited settings.

## Purpose
This project provides reusable, transparent examples that help healthcare workers and researchers organise synthetic clinical data, check data quality, and produce simple descriptive summaries.

## Current features
- A synthetic DKA-style dataset generator for demonstration and training.
- Basic data-quality checks for missing values and duplicate records.
- A descriptive summary script using Python and pandas.

## Quick start
1. Install Python 3.10 or later.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the example:

   ```bash
   python src/analyse_demo_data.py
   ```

The script creates and analyses synthetic data only. It does not use real patient records.

## Project principles
- Privacy first: never commit identifiable patient data, hospital records, or confidential research material.
- Reproducibility: document assumptions and keep analysis steps transparent.
- Local relevance: design resources that can be adapted to different clinical and research settings.
- Open collaboration: welcome issues, suggestions, and pull requests.

## Scope and disclaimer
This repository is an educational and research-support project. It is not a medical device, does not provide clinical decision-making, and must not be used to guide individual patient care. Validate all methods before research or operational use.

## Roadmap
- Add configurable data dictionaries and validation rules.
- Add reusable descriptive-analysis templates.
- Add quality-improvement run charts using clearly documented methods.
- Improve tests, documentation, and examples with community feedback.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).
