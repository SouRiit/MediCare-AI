import csv
import io
import os
from urllib.request import urlopen

url = "https://zenodo.org/records/4482922/files/test.csv"

output_path = "dataset/raw/medal_sample_1000.csv"

os.makedirs("dataset/raw", exist_ok=True)

print("Connecting to MeDAL Dataset...")

with urlopen(url, timeout=60) as response:
    text_stream = io.TextIOWrapper(response, encoding="utf-8", newline="")
    reader = csv.reader(text_stream)

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for i, row in enumerate(reader):
            writer.writerow(row)

            if i >= 1000:
                break

print("Dataset downloaded successfully!")
print("Saved at:", output_path)