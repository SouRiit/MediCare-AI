
import pandas as pd

file_path = "dataset/raw/medal_sample_1000.csv"

df = pd.read_csv(file_path, encoding="utf-8-sig")

print("Columns:", df.columns.tolist())

for i in range(10):

    row = df.iloc[i]

    text = str(row["TEXT"])
    location = int(row["LOCATION"])
    abbreviation = str(row["LABEL"])

    words = text.split()

    print("\n" + "=" * 60)
    print("Example:", i + 1)
    print("Abbreviation:", abbreviation)
    print("Location:", location)
    print("Expected:", abbreviation)

    if 0 <= location < len(words):
        print("Word at location:", words[location])

        start = max(0, location - 10)
        end = min(len(words), location + 11)

        print("Context:", " ".join(words[start:end]))
    else:
        print("Location outside word range!")

    print("Total words:", len(words))
