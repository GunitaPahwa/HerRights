import pandas as pd
from ai_service import generate_law_summary
from legal_source import fetch_legal_source, extract_relevant_sections
from legal_provisions import get_relevant_sections

rights = pd.read_csv("data/legal_rights.csv")
title = input("Enter legal right title: ").strip()
record = rights[rights["title"] == title].iloc[0]
print("Selected right: ", title)
sections = get_relevant_sections(title)
print("Relevant sections: ", sections)
print("\nfetching official legal source...")
source_text = fetch_legal_source(record["source_url"])
print("Extracting statutory provisions...")
extracted_sections = extract_relevant_sections(source_text, sections)
print("Extracted sections:", list(extracted_sections.keys()))
print("\ngenerating ai law summary...\n")
summary = generate_law_summary(
    title=title,
    law=record["law"],
    extracted_sections=extracted_sections
)
print("=" * 70)
print("AI LAW SUMMARY")
print("=" * 70)
print(summary)

# try:
#     response = generate_ai_response(
#         "Reply with exactly: HerRights AI is connected successfully."
#     )
#     print(response)

# except Exception as error:
#     print("Error type:", type(error).__name__)
#     print("Status code:", getattr(error, "code", "Unknown"))
#     print("Error details:", str(error))
#     print("AI connection failed.")