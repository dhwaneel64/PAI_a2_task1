Task 1 – Public Health Data Analysis Application

## Overview

This project implements a command-line based public health data analysis system using a COVID-19 dataset.
The application focuses on data cleaning, structured analysis, filtering, and persistence using a modular
Python-based design. The system prioritises correctness, clarity, and testability over user interface design
and follows a Test-Driven Development (TDD) approach.

---

## Features

- Cleaning and validation of raw CSV public health data
- Summary statistics (total, average, highest, lowest)
- Country-level and continent-level analysis
- Threshold-based filtering (vaccination rate, CFR, density metrics)
- Top-N and Bottom-N country comparisons
- Data persistence using SQLite with full CRUD operations
- Export of processed data and summaries to CSV files
- Automatic logging of user actions

---

## How to Run

1. Ensure Python 3.9+ is installed
2. Navigate to the task1 directory
3. Run the application using:

```bash
python main.py
```

---

## Module Structure

- data_loader.py – Loads CSV data into Python structures
- cleaning.py – Cleans and validates raw dataset values
- filters.py – Implements analytical and threshold filters
- summaries.py – Computes aggregates and rankings
- dblayer.py – Handles SQLite database operations
- ui.py – Command-line interface and control flow
- exporter.py – CSV export functionality
- logger.py – Logs user actions

---

## Dataset

The dataset used is a public COVID-19 dataset containing country-level and continent-level indicators such as
cases, deaths, population, and vaccination counts. The dataset includes missing and aggregated entries, which
are handled during the cleaning stage.

Source:
https://ourworldindata.org/covid-deaths](https://github.com/owid/covid-19-data/blob/master/public/data/latest/owid-covid-latest.csv

---

## Development Approach

The system was developed using a modular design and Test-Driven Development (TDD). Each core module was
implemented only after defining unit tests, ensuring correctness and reliability. The application avoids
unnecessary complexity and focuses on using simple data structures taught during the module.

---

## Notes

- The user interface is intentionally minimal and CLI-based
- Visualisations are included only where they add analytical value
- The project is designed for correctness and clarity rather than real-time performance

## Author

Dhwaneel Patel

Student ID: 5757171

MSc Applied Artificial Intelligence

University of Warwick
