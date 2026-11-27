import re
import requests
import pymupdf
from bs4 import BeautifulSoup

def clean_text(text):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[^\S\n]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def extract_pdf_text(content):
    pages = []
    with pymupdf.open(stream=content, filetype="pdf") as document:
        for page in document:
            page_text = page.get_text()
            if page_text.strip():
                pages.append(page_text)

    return clean_text("\n".join(pages))

def extract_html_text(content):
    soup = BeautifulSoup(content, "html.parser")
    for element in soup([
        "script", "style", "nav", "header", "footer", "aside", "noscript"
    ]):
        element.decompose()

    main_content = (
        soup.find("main") or soup.find("article") or soup.body or soup
    )

    return clean_text(main_content.get_text(separator="\n", strip=True))

def fetch_legal_source(source_url):
    if not source_url:
        raise ValueError("no offical legal source available.")

    headers = {"User-Agent": "HerRights/1.0 (Educational Project)"}
    response = requests.get(source_url, headers=headers, timeout=30)
    response.raise_for_status()
    content_type = response.headers.get("Content-Type", "").lower()
    if ("application/pdf" in content_type or response.content.startswith(b"%PDF")):
        text = extract_pdf_text(response.content)
    elif ("text/html" in content_type or "application/xhtml+xml" in content_type):
        text = extract_html_text(response.content)
    else:
        raise ValueError("Unsupported legal source format.")

    if len(text) < 200:
        raise ValueError("Insufficient legal text could be extracted.")

    return text

SECTION_PATTERN = re.compile(
    r"(?m)^[ \t]*"
    r"(?:\d+\[\s*)?"
    r"(?P<number>\d+[A-Z]?)\.[ \t]*"
    r"(?P<heading>[^\u2014\u2013\u2015\n]{1,350}?"
    r"(?:\n(?![ \t]*\d+[A-Z]?\.)"
    r"[^\u2014\u2013\u2015\n]{1,350}?){0,2})"
    r"\.[ \t]*[\u2014\u2013\u2015]"
)

def find_section_headings(text):
    headings = []
    for match in SECTION_PATTERN.finditer(text):
        headings.append({
            "number": match.group("number"),
            "heading": " ".join(match.group("heading").split()),
            "start": match.start()
        })

    return headings

def find_main_act_headings(text):
    headings = find_section_headings(text)
    main_headings = []
    started = False
    previous_number = 0
    for heading in headings:
        number = heading["number"]
        numeric_part = int(re.match(r"\d+", number).group())
        if not started:
            heading_text = heading["heading"].lower()
            if (number == "1" and ("short title" in heading_text or "title, extent and commencement" in heading_text)):
                started = True
            else:
                continue

        if numeric_part < previous_number:
            break
        if any(
            item["number"] == number 
            for item in main_headings
        ):
            break

        main_headings.append(heading)
        previous_number = numeric_part

    return main_headings

def clean_section_text(text):
    text = re.sub(r"(?m)^[ \t]*IndiaCode[ \t]*\n(?:[ \t]*\n)*[ \t]*\d+[ \t]*$", "", text)
    text = re.sub(r"(?m)^[ \t]*IndiaCode[ \t]*$", "", text)
    text = re.sub(r"(?m)^[ \t]*-[ \t]*\d+[ \t]*-[ \t]*$", "", text)
    text = re.split(r"(?m)^[ \t]*STATE AMENDMENTS?[ \t]*$", text, maxsplit=1)[0]
    text = re.split(r"(?m)^[ \t]*CHAPTER[ \t]+[IVXLCDM]+[ \t]*$", text, maxsplit=1)[0]
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def extract_relevant_sections(text, sections):
    headings = find_main_act_headings(text)
    if not headings:
        raise ValueError("Statutory section headings could not be identified.")

    extracted_sections = {}
    for index, heading in enumerate(headings):
        section_number = heading["number"]
        if section_number not in [str(section) for section in sections]:
            continue
        
        start = heading["start"]
        if index + 1 >= len(headings):
            continue

        end = headings[index + 1]["start"]
        section_text = clean_section_text(text[start:end])
        extracted_sections[section_number] = section_text

    missing_sections = [
        str(section)
        for section in sections
        if str(section) not in extracted_sections
    ]
    if missing_sections:
        raise ValueError("Could not reliably extract sections: " + ", ".join(missing_sections))

    return extracted_sections