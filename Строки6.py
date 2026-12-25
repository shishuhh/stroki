results = {
    "Аня": 85,
    "Борис": 54,
    "Вера": 91
}

for name, score in results.items():
    if score >= 60:
        print(name, "-", score)