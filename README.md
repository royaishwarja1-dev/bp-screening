# Blood Pressure Screening App

A simple web app for a planned free blood pressure screening organized by Revive 313. A volunteer types in a reading, and the app labels it, saves it and counts the results.

## What it does
- Records a name and the top and bottom blood pressure numbers
- Labels each reading using the ranges below
- Shows an error if the name or a number is missing
- Saves each reading with the date to a CSV file
- Counts how many readings are in each range

## Ranges (adults)
The app checks these in order and uses the first match.

| Label | Rule |
|---|---|
| Severe | top over 180 or bottom over 120 |
| Stage 2 High | top 140 or more, or bottom 90 or more |
| Stage 1 High | top 130 or more, or bottom 80 or more |
| Elevated | top 120 or more |
| Low | top under 90 or bottom under 60 |
| Normal | anything else |

The high ranges follow the American Heart Association. The Low cutoff follows Mayo Clinic.

## Built with
Python and Streamlit

## How to run it
```
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

## Important
- This is a screening tool, not a medical diagnosis.
- Readings are saved to `BloodPressureData.csv` on the computer running the app. That file is not included here.

## Still to improve
- Show a friendly message when there are no readings yet
- Warn if the two numbers look swapped
- Tell volunteers what to do after a Severe reading
