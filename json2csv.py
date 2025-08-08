## json2csv
## takes a json file as input, puts it out to a csv file
## 2025 Yves Jeanrenaud
## https://github.com/yjeanrenaud/json2csv

import json
import pandas as pd
import sys

if len(sys.argv) != 3:
    print(f"Usage: {sys.argv[0]} <input.json> <output.csv>")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]

# Read JSON file
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv(output_file, index=False)

print(f"CSV saved as {output_file}")
