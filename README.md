# Log Analyser 📊

A simple Python tool that analyses log files and summarises the frequency of different log levels.

## Features
- Reads a log file line by line
- Detects log levels using regular expressions
- Supports:
  - INFO
  - WARNING
  - ERROR
  - DEBUG
  - CRITICAL
- Outputs a summary of occurrences

## Example Log Format
2026-03-25 09:19:03 ERROR Failed to connect to database

## How It Works
1. User inputs the path to a log file
2. The program validates the file path
3. Each line is scanned using regex
4. Log levels are extracted and counted
5. A summary is printed

## Example Output
INFO: 5
DEBUG: 2
WARNING: 2
ERROR: 2
CRITICAL: 1

## How It Works
1. User inputs the path to a log file
2. The program validates the file path
3. Each line is scanned using regex
4. Log levels are extracted and counted
5. A summary is printed

## How to Run
1. Make sure Python is installed
2. Run the script:
   python main.py
3. Enter the file path when prompted

## Technologies Used
- Python
- re (Regular Expressions)
- pathlib
- collections.Counter