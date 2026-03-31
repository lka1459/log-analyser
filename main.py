#Importing necessary libraries 
from typing import List, Match, Dict
import re
from pathlib import Path
from collections import Counter

#Define the file path and regex pattern
log_file: Path = Path(input("Enter the log file's path: "))
pattern: str = r"(\bERROR\b|\bWARNING\b|\bINFO\b|\bDEBUG\b|\bCRITICAL\b)"

#Validate the file path
try:
    log_file.resolve(strict=True)
except FileNotFoundError:
    print("Error: The file you're trying to access does not exist.")
    is_valid: bool = False
else:
    print("File path confirmed.")
    is_valid: bool = True

#Log Counter/Analyser function
def main() -> str:
    log_levels: List[str] = []

    with log_file.open(mode="r") as file:
        for line in file:
            match: Match = re.search(pattern, line)
            if match:
                word: str = match.group(1)
                log_levels.append(word)
        counts: Dict[str, int] = Counter(log_levels)
        output: str = ""
        for key, val in counts.items():
            output += f"{key}: {val}\n"
    return output.strip()

#Runs the function only if file path exists
if is_valid:
    print(main())