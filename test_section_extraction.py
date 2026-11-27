import pandas as pd
from legal_source import fetch_legal_source, extract_relevant_sections
from legal_provisions import get_relevant_sections

rights = pd.read_csv("data/legal_rights.csv")

# test_titles = [
#     "Workplace sexual harassment", "Economic abuse", "Maintenance",
#     "Online impersonation and fake profiles", "Maternity benefits",
#     "Child custody and welfare", "Daughter's inheritance in Hindu coparcenary",
#     "Stalking", "Equal remuneration and discrimination", 
#     "Divorce and judicial separation", "Child marriage concerns"
# ]

test_titles = rights["title"].tolist()

successful = 0
source_cache = {}
with open("section_extraction_output.txt", "w", encoding="utf-8") as output:
    for title in test_titles:
        print(f"Testing: {title}")
        output.write("\n" + "=" * 70 + "\n")
        output.write(title + "\n")
        output.write("=" * 70 + "\n")

        try:
            record = rights[rights["title"] == title].iloc[0]
            sections = get_relevant_sections(title)
            source_url = record["source_url"]
            if source_url not in source_cache:
                source_cache[source_url] = fetch_legal_source(source_url)
            text = source_cache[source_url]
            extracted = extract_relevant_sections(text, sections)
            for number, content in extracted.items():
                output.write(f"\nSECTION {number}\n")
                output.write(f"Characters: {len(content)}\n\n")
                output.write(content + "\n")
            
            output.write("\nPASS\n")
            successful += 1
            print("PASS")
        except Exception as e:
            output.write(f"\nFAIL: {e}\n")
            print(F"FAIL: {e}")

    result = (f"Successful extractions: {successful}/{len(test_titles)}")
    output.write("\n" + result + "\n")
    print(result)