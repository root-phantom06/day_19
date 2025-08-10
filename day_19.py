import json
import os
from collections import Counter
from functools import reduce

# Exercise Level 1
# Number 1


def count_lines_and_words(path):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
        num_lines = len(lines)
        num_words = reduce(lambda acc, line: acc + len(line.split()), lines, 0)
    return num_lines, num_words


# Data folder
folder = "data"

# Files in data folder
files = [
    "obama_speech.txt",
    "michelle_obama_speech.txt",
    "donald_speech.txt",
    "melina_trump_speech.txt",
]
# We loop each file and we print the result

for file in files:
    file_path = os.path.join(folder, file)
    lines, words = count_lines_and_words(file_path)
    print(f"{file} : There is {lines}  lines and {words} words")

# Number 2


def most_most_spoken_languages(file, n):
    with open(file, encoding="utf-8") as f:
        countries = json.load(f)

    languages = []
    for country in countries:
        languages.extend(country.get("languages", []))

    languages_numbers = Counter(languages)

    # Sort to have most the most in top_n
    return [(count, language) for language, count in languages_numbers.most_common(n)]


file_path = "data/countries_data.json"

print(most_most_spoken_languages(file_path, 6))

# Number 3


def most_populated_countries(file, n):
    with open(file, encoding="utf-8") as f:
        countries = json.load(f)

    sorted_countries = sorted(
        countries, key=lambda country: country.get("population", 0), reverse=True
    )

    return [
        {"country": c["name"], "population": c["population"]}
        for c in sorted_countries[:n]
    ]


print(most_populated_countries(file_path, 6))
