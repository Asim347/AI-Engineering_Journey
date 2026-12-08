
import csv
from pathlib import Path


def load_glossary(path):
    glossary = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            glossary.append(row)

    return glossary


def search_item(glossary, search):
    for row in glossary:
        if row["term"].lower() == search.lower():
            return row

    return None


def display_glossary(glossary):
    for row in glossary:
        print("\nTerm:", row["term"])
        print("Definition:", row["definition"])
        print("Category:", row["category"])


def search_category(glossary, category):
    results = []

    for row in glossary:
        if row["category"].lower() == category.lower():
            results.append(row)

    return results