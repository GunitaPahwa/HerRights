import pandas as pd
from legal_provisions import get_relevant_sections

rights = pd.read_csv("data/legal_rights.csv")
successful = 0

for title in rights["title"]:
    sections = get_relevant_sections(title)
    if sections:
        print(f"PASS: {title} -> {sections}")
        successful += 1
    else: 
        print(f"FAIL: {title}")

print("-" * 60)
print(f"Successfully mapped rights: {successful}/{len(rights)}")