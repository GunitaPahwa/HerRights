<p align="center">
  <img src="assets/logo.png" alt="HerRights logo" width="130">
</p>

# HerRights

**An AI-Enhanced Web Platform for Women's Legal Rights Awareness and Personalized Guidance**

[![Live App](https://img.shields.io/badge/Live%20App-Streamlit-456B5A)](https://herrights-india.streamlit.app/)
![Python](https://img.shields.io/badge/Python-Programming-702F46)
![SQLite](https://img.shields.io/badge/SQLite-Database-456B5A)
![Gemini](https://img.shields.io/badge/Google%20Gemini-AI-702F46)

**Live application:** [https://herrights-india.streamlit.app/](https://herrights-india.streamlit.app/)

## Overview

HerRights is a women's legal rights awareness and guidance platform focused on Indian law. Developed as a summer training project, it helps users explore legal protections, identify potentially relevant rights, understand selected statutory provisions and prepare editable complaint drafts.

## Problem Statement

Legal information is often difficult to locate and understand, particularly for individuals unfamiliar with statutory language and legal procedures. Women facing workplace harassment, domestic violence, financial abuse, family disputes or safety concerns may struggle to identify relevant protections and possible next steps.

## Proposed Solution

HerRights brings categorized legal information, keyword-based guidance, optional AI-assisted explanations, complaint drafting and support resources together in a single web application. It is an educational prototype, not a substitute for professional legal advice.

## Key Features

| Module | Features |
| --- | --- |
| Home | Introduction and shortcuts to legal rights categories. |
| Explore Rights | 35 curated rights entries across five categories, keyword search, category filtering, results counter and official legal source links. |
| AI Law Summarizer | Retrieves official legal documents, extracts selected statutory sections and generates simplified explanations of the selected right using Gemini. |
| Standard Legal Guidance | Rule-based matching of user descriptions to relevant legal rights, possible remedies and suggested next steps without requiring AI. |
| AI Legal Guidance | Optional structured, personalized explanations based on matched legal records. |
| AI Follow-up Chat | Context-aware follow-up questions within the current guidance session, with an option to clear the conversation. |
| Complaint Generator | Guidance-to-complaint integration, editable complaint drafts, suggested submission authorities and plain-text downloads. |
| Help & Support | Emergency information, legal aid resources and support portals. |

### Legal Rights Categories

- Workplace Rights
- Domestic Violence
- Marriage & Family
- Financial & Property Rights
- Safety & Protection

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic, matching rules and data processing |
| Streamlit | Web interface and session management |
| SQLite | Local legal rights database |
| Pandas | CSV data handling |
| Google Gemini API (`google-genai`) | AI guidance, follow-up responses and legal explanations |
| Requests | Retrieval of official legal documents |
| Beautiful Soup | HTML text extraction |
| PyMuPDF | PDF text extraction |
| HTML and CSS | Custom interface styling |
| Git and GitHub | Version control and source hosting |
| Streamlit Community Cloud | Web application deployment |

## How It Works

1. Legal rights data is imported from a CSV file into SQLite.
2. Users can search and filter legal records or describe a situation for rule-based matching.
3. When AI guidance is enabled, the matched records and user description provide context for Gemini-generated guidance. Follow-up questions use relevant conversation context.
4. The AI Law Summarizer retrieves the linked official document and extracts the statutory sections mapped to the selected right before generating an explanation.
5. Users can review relevant protections and prepare an editable complaint draft or access support resources.

## Project Structure

```text
HerRights/
├── app.py                       # Main application and page routing
├── home.py                      # Home page
├── navigation.py                # Navigation controls
├── explore_rights.py            # Rights search, filtering and AI summaries
├── guidance.py                  # Standard legal guidance
├── matching_rules.py            # Legal matching and complaint mapping rules
├── ai_service.py                # Gemini API integration
├── legal_source.py              # Official document retrieval and extraction
├── legal_provisions.py          # Right-to-statutory-section mappings
├── complaint.py                 # Complaint drafting and submission guidance
├── support.py                   # Help and support resources
├── database.py                  # SQLite database operations
├── styles.py                    # Custom CSS
├── data/
│   └── legal_rights.csv         # Curated legal rights dataset
├── assets/                      # Logo and interface illustrations
├── .streamlit/
│   └── config.toml              # Streamlit configuration
├── test_ai.py                   # AI integration tests
├── test_legal_source.py         # Legal source retrieval tests
├── test_legal_provisions.py     # Statutory mapping tests
├── test_section_extraction.py   # Section extraction tests
├── requirements.txt             # Python dependencies
├── .gitignore                   # Excluded local and sensitive files
└── README.md                    # Project documentation
```

The SQLite database (`herrights.db`) is generated locally by the application and is not tracked in Git.

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/GunitaPahwa/HerRights.git
cd HerRights
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AI features (optional)

Obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a local file named `.streamlit/secrets.toml` and add:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

Never commit real API keys or the secrets file to GitHub. Standard legal guidance does not require a Gemini API key.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

## Deployment

HerRights is hosted on Streamlit Community Cloud using the GitHub repository, the `main` branch and `app.py` as the entry point. The Gemini API key is configured separately using Streamlit Cloud secrets.

**Live demo:** [Open HerRights](https://herrights-india.streamlit.app/)

## Testing and Validation

Final manual deployment testing covered all five pages, search and filtering, AI features, complaint generation, navigation, session management and runtime behaviour.

| Module | Passed | Total |
| --- | ---: | ---: |
| Application Launch and Home | 5 | 5 |
| Search and Filtering | 11 | 11 |
| AI Law Summarizer | 10 | 10 |
| Standard Legal Guidance | 10 | 10 |
| AI Legal Guidance | 7 | 7 |
| AI Follow-up Chat | 11 | 11 |
| Complaint Generator | 8 | 8 |
| Navigation and Session Management | 9 | 9 |
| Help & Support | 4 | 4 |
| Final Deployment and UI Checks | 7 | 8 |
| **Total** | **82** | **83** |

- Passed: 82; failed: 0; skipped: 1; pending: 0.
- Executed test pass rate: 100% (82/82).
- The latest deployed version verification (D01) was skipped.
- Local official source retrieval: 12/12 successful.
- Local statutory section extraction: 35/35 successful.

The results represent functional testing of the academic prototype, not comprehensive legal, security or privacy validation.

## Current Limitations

- Legal information is curated and may not cover every applicable law, amendment, judicial interpretation or individual circumstance.
- Standard guidance relies on keyword-based matching and may not fully understand complex or ambiguous situations.
- AI-generated content may contain inaccuracies. AI features depend on external API availability, usage limits and access to official legal documents.
- The AI-powered functionality relies on an external language model API and is subject to its data processing and privacy policies. Advanced automated anonymization is not implemented in the current prototype.
- Comprehensive legal accuracy, privacy, security, emergency handling and mobile responsiveness reviews remain outstanding.
- Generated complaints are editable drafts, not official filings.

## Future Scope

- Expand and periodically review the legal rights dataset and statutory mappings.
- Improve contextual matching, legal accuracy and emergency handling.
- Enhance mobile responsiveness, accessibility and multilingual support.
- Improve reliability when external AI services or official sources are unavailable.
- **Enhanced Data Privacy and Security:** The platform may be further enhanced through automated detection and anonymization of sensitive user information, privacy-preserving AI processing, and improved data protection mechanisms to minimize the disclosure of confidential information to external AI services.

## Disclaimer

HerRights is an academic prototype intended for educational and legal awareness purposes only. It does not provide professional legal advice, guarantee legal outcomes or submit complaints to authorities.

Use only fictional, non-sensitive scenarios with AI-powered features. Avoid entering names, addresses, identification numbers or other confidential information. For real sensitive concerns, use standard guidance without disclosing identifying details, and consult a qualified legal professional or appropriate legal aid service.

If you are in immediate danger in India, contact emergency services at **112**.