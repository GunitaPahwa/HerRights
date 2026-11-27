from legal_source import fetch_legal_source
import pandas as pd

rights = pd.read_csv("data/legal_rights.csv")
sources = rights["source_url"].dropna().unique()
successful = 0

for number, source_url in enumerate(sources, start=1):
    print(f"\nSource {number}/{len(sources)}")
    print(source_url)
    try:
        text = fetch_legal_source(source_url)
        print("Status: SUCCESS")
        print(f"Characters extracted: {len(text)}")
        print(f"Preview: {text[:400]}")
        successful += 1
    except Exception as e:
        print(f"Status: FAILED")
        print(f"Error: {e}")

    print("-" * 60)

print(f"\nSuccessful sources: {successful}/{len(sources)}")