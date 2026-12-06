import json
from pathlib import Path

def convert_large_ints(obj):
    if isinstance(obj, dict):
        return {
            key: convert_large_ints(value)
            for key, value in obj.items()
        }

    elif isinstance(obj, list):
        return [convert_large_ints(item) for item in obj]

    elif type(obj) is int and abs(obj) > 2**53 - 1:
        return {"$numberLong": str(obj)}

    return obj


for i in range(3, 11):
    infile_name = f"Eurovision{i}.json"
    outfile_name = f"Eurovision{i}_converted.json"

    if not Path(infile_name).exists():
        continue

    count = 0
    with open(infile_name, "r", encoding="utf-8") as infile, \
         open(outfile_name, "w", encoding="utf-8") as outfile:

        for line in infile:
            if line.strip():
                tweet = json.loads(line)
                converted = convert_large_ints(tweet)
                outfile.write(json.dumps(converted) + "\n")
                count += 1