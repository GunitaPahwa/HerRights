import streamlit as st
from database import search_legal_rights
from legal_source import fetch_legal_source, extract_relevant_sections
from legal_provisions import get_relevant_sections
from ai_service import generate_law_summary

@st.cache_data(ttl=3600, max_entries=12, show_spinner=False)
def get_cached_legal_source(source_url):
    return fetch_legal_source(source_url)

def show_ai_law_summary(title, law, source_url, button_container):
    if not source_url:
        return

    sections = get_relevant_sections(title)
    if not sections:
        return
    if "law_summaries" not in st.session_state:
        st.session_state["law_summaries"] = {}

    summaries = st.session_state["law_summaries"]
    summary_key = (title, law, source_url, tuple(sections))
    if summary_key not in summaries:
        if button_container.button(
            "Explain This Right with AI",
            key=f"ai_summary_{title}",
            icon=":material/auto_awesome:"
        ):
            try:
                with st.spinner("Retrieving official legal provisions..."):
                    source_text = get_cached_legal_source(source_url)
                    extracted_sections = extract_relevant_sections(source_text, sections)

                with st.spinner("Generating a simplified legal explanation..."):
                    summary = generate_law_summary(
                        title=title,
                        law=law,
                        extracted_sections=extracted_sections
                    )
                summaries[summary_key] = summary
            except Exception as e:
                print(f"Law summary error ({title}): {type(e).__name__}: {e}", flush=True)
                st.error(
                    "The AI explanation could not be generated at the moment. Please "
                    "try again later. You can still access the official legal source above."
                )

    if summary_key in summaries:
        with st.expander(
            "AI-generated Legal Explanation",
            expanded=True,
            icon=":material/auto_awesome:"
        ):
            st.markdown(
                "<div class='ai-statutory-sections'>"
                "Based on selected statutory sections: "
                + ", ".join(str(section) for section in sections)
                + "</div>",
                unsafe_allow_html=True
            )
            st.markdown(summaries[summary_key])
            st.divider()
            st.caption(
                "This AI-generated explanation is based on selected provisions from "
                "the linked official legal source. It may not cover all applicable "
                "laws, amendments or judicial interpretations. It is intended for "
                "educational purposes and is not a substitute for professional legal advice."
            )

def show_explore_rights():
    st.title("Explore Your Rights")
    st.write("Learn about your legal rights under Indian law.")
    categories = ["All Categories", "Workplace Rights", "Domestic Violence", "Marriage & Family",
                  "Financial & Property Rights", "Safety & Protection"]

    selected_category = st.session_state.pop("selected_category", None)
    if selected_category in categories:
        st.session_state["explore_category"] = selected_category
        st.session_state["rights_search"] = ""
    elif "explore_category" not in st.session_state:
        st.session_state["explore_category"] = categories[0]

    with st.container(key="rights_filter"):
        search_col, category_col = st.columns([2, 1], gap="medium")
        with search_col:
            keyword = st.text_input(
                "Search your rights:",
                placeholder="e.g. harassment, maternity, inheritance...",
                key="rights_search"
            )

        with category_col:
            category = st.selectbox(
                "Select a category:",
                categories,
                key="explore_category"
            )

    rights = search_legal_rights(keyword, category)
    if rights:
        st.markdown(
            f"<div class='rights-results-count'>"
            f"Showing <strong>{len(rights)}</strong> legal "
            f"{'right' if len(rights) == 1 else 'rights'}"
            f"</div>",
            unsafe_allow_html=True
        )
        for title, description, law, source_url in rights:
            with st.container(border=True, key=f"rights_card_{category}_{title}"):
                st.markdown(
                    f"<h3 style='font-family: Georgia, serif; font-size: 24px; "
                    f"color: #702F46; margin: -5px 0 -5px 0;'>{title}</h3>",
                    unsafe_allow_html=True
                )
                st.markdown(
                    f"<p style='margin: 0 0 10px 0; line-height: 1.5;'>{description}</p>",
                    unsafe_allow_html=True
                )
                st.markdown(f"""
                    <div style="background-color: #EAE5DD; border-radius: 8px; 
                    padding: 10px 16px; margin: 0 230px 12px 0; font-size: 14px;">
                        <span style="color: #702F46; font-weight: 600;">
                            Applicable Law:
                        </span>
                        <span style="color: #342D30;">
                            {law}
                        </span>
                    </div>
                """, unsafe_allow_html=True)

                if source_url:
                    with st.container(key=f"rights_actions_{title}"):
                        source_col, ai_col, space_col = st.columns([1, 1, 4], gap="small")
                        with source_col:
                            st.link_button(
                                "View Official Legal Source",
                                source_url,
                                icon=":material/menu_book:"
                            )

                    show_ai_law_summary(title, law, source_url, ai_col)

    else:
        st.info("No matching legal rights found. Try a different keyword or category.")                