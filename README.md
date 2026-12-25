# Weekly Study Time Tracker

A menu-driven Python program for recording study sessions over one week.

## Features
- Add a session (day, subject, minutes)
- View saved sessions from `study_log.csv`
- Calculate total, average, and longest session using NumPy
- Group study minutes by subject and day using Pandas
- Display a subject bar chart and a day-wise line chart using Matplotlib
- Handle invalid entries and a missing CSV file with clear messages

## Requirements
Python 3.9+ and these packages:
```bash
pip install numpy pandas matplotlib
```

## Run
Keep `weekly_study_tracker.py` and `study_log.csv` in the same folder, then run:
```bash
python weekly_study_tracker.py
```
The program creates `study_log.csv` with a header if the file is missing. New sessions are appended to the CSV and remain available the next time the program runs.

## CSV format
`day,subject,minutes` where day is 1–7 (Monday–Sunday) and minutes is a positive whole number.

## Sample test results
1. Valid entry: `1,Python,45` -> `Study session saved successfully.`
2. Invalid minutes: `0` -> `Invalid entry: Minutes must be a positive whole number.`
3. Missing CSV: remove or rename `study_log.csv`, then start the program -> it reports that no saved CSV was found and creates a new file with the header.

## Observations from the sample charts
1. Python has the highest recorded study time (260 minutes), followed by Mathematics (190 minutes) and Electronics (130 minutes).
2. Friday and Sunday are tied for the highest daily total (115 minutes each). Saturday has the lowest total (35 minutes).
