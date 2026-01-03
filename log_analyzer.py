import json


with open("app.log", "r") as r:
    content = r.readlines()
    clean = {}
    for line in content:
        if line == "":
            continue
        line = line.strip()
        if ":" not in line:
            continue
        parts = line.split(":", 1)
        print(parts)
        level = parts[0]
        print(level)
        print(clean)
        if level in clean:
            clean[level] += 1
        else:
            clean[level] = 1
with open("report.json", "w") as f:
    json.dump(clean, f, ensure_ascii=False, indent=2)