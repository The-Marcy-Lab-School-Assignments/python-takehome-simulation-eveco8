# NYC 311 Service Requests Analysis

## How to Run

1. Make sure you have Python 3 installed.
2. Navigate to this folder in your terminal.
3. Run the script:

python3 analysis.py

Output will be saved to `output.txt`. The console will confirm when the file has been written.

## What This Script Does

[Write 2-3 sentences describing what your script does in plain English.]

I looped through `reader` and checked each `row` for requests that were open then kept track of it in a variable. Then I counted the complaint types and organized it into an object and got the most common complain type using the `max()` function. Then I counted the requests submitted per borough and kept track of that in another object. Then I used the `sorted()` function to alphabetize it and looped through the object to print the key-value pairs.

## Dependencies

This script uses only Python's built-in libraries: `csv`.

## Notes

[Optional: anything you want to flag about your approach or assumptions.]
