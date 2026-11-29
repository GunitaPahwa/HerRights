import streamlit as st

#Import functions from our other Python files
from styles import apply_styles
import importlib
import styles
importlib.reload(styles)

from home import show_home
from navigation import show_navigation
from database import create_database, import_legal_data, get_rights_by_category
from explore_rights import show_explore_rights
from guidance import get_legal_guidance, personalize_guidance, suggest_complaint_type
from complaint import generate_complaint, get_submission_guidance
from support import show_support
from ai_service import generate_ai_guidance, generate_followup_response
from html import escape
import re
from datetime import datetime

def extract_incident_date(text):
    patterns = [
        r"\b\d{1,2}/\d{1,2}/\d{4}\b",
        r"\b\d{1,2}\s+[A-Za-z]+\s+\d{4}\b"
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            for date_format in ("%d/%m/%Y", "%d %B %Y", "%d %b %Y"):
                try:
                    return datetime.strptime(match.group(), date_format).date()
                except ValueError:
                    continue
    return None

def extract_incident_location(text):
    patterns = [
        r"\b(?:incident occurred|incident happened|happened|occurred)\s(?:at|in)\s+([A-Za-z ]+?)(?:[.,]|$)",
        r"\b(?:at our|at my|in our|in my)\s(home|house|workplace|company|office)\b",
        r"\blive\b[^.!?]{0,80}?\bin\s+([A-Za-z ]+?)(?:[.,]|$)",
        r"\bresid(?:e|ing)\s+in\s+([A-Za-z ]+?)(?:[.,]|$)"
    ]
    for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
    return ""

#Configure the website
st.set_page_config(
    page_title="HerRights",
    page_icon="⚖️",
    layout="wide"
)
styles.apply_styles() 
create_database()
import_legal_data()

def reset_legal_guidance():
    guidance_keys = [
        "legal_guidance_session", "legal_chat_history", "saved_guidance_input",
        "saved_ai_preference", "guidance_input_widget", "enable_ai_guidance"
    ]
    for key in guidance_keys:
        st.session_state.pop(key, None)

#Homepage
page = show_navigation()

previous_page = st.session_state.get("previous_page")
if previous_page != page:
    related_pages = {"Legal Guidance", "Complaint Generator"}
    if previous_page in related_pages and page not in related_pages:
        reset_legal_guidance()
    st.session_state["previous_page"] = page

#Homepage
if page == "Home":
    show_home()

#Explore rights page
elif page == "Explore Rights":
    show_explore_rights()

#Legal guidance page
elif page == "Legal Guidance":
    if "legal_guidance_session" not in st.session_state:
        st.session_state["legal_guidance_session"] = None
    if "legal_chat_history" not in st.session_state:
        st.session_state["legal_chat_history"] = []
    if "saved_guidance_input" not in st.session_state:
        st.session_state["saved_guidance_input"] = ""
    if "saved_ai_preference" not in st.session_state:
        st.session_state["saved_ai_preference"] = False
    if "guidance_input_widget" not in st.session_state:
        st.session_state["guidance_input_widget"] = (
            st.session_state["saved_guidance_input"]
        )
    if "enable_ai_guidance" not in st.session_state:
        st.session_state["enable_ai_guidance"] = (
            st.session_state["saved_ai_preference"]
        )

    def save_guidance_input():
        if "guidance_input_widget" in st.session_state:
            st.session_state["saved_guidance_input"] = (
                st.session_state["guidance_input_widget"]
            )

    def save_ai_preference():
        if "enable_ai_guidance" in st.session_state:
            st.session_state["saved_ai_preference"] = (
                st.session_state["enable_ai_guidance"]
            )

    st.title("Get Legal Guidance")
    st.write("Describe your situation to understand your "
             "legal rights and possible next steps.")

    user_issue = st.text_area(
        "Describe the issue you are facing:",
        placeholder=(
            "For example: I am facing harassment at my workplace and "
            "want to understand my legal rights and options..."
        ),
        height=150,
        key="guidance_input_widget",
        on_change=save_guidance_input
    )
    st.markdown("""
        <div class="guidance-privacy">
            <div class="guidance-privacy-title">
                🔒 Your Privacy Matters
            </div>
            <p>
                Aviod sharing names, addresses, phone numbers, identification
                numbers or other personal, confidential or sensitive information.
            </p>
            <div class="guidance-privacy-separator"> </div>
            <p>
                AI-powered guidance uses Google Gemini, an external AI service.
                Submitted information may be processed and retained according to its
                data usage policies. Use only fictional, non-sensitive scenarios
                with AI. For real sensitive concerns, use standard guidance.
            </p>
        </div> 
    """, unsafe_allow_html=True)

    use_ai = st.checkbox(
        "Enable AI-powered personalized guidance",
        key="enable_ai_guidance",
        on_change=save_ai_preference
    )

    if st.button("Get Guidance", key="get_guidance_btn"):
        st.session_state["legal_guidance_session"] = None
        st.session_state["legal_chat_history"] = []
        if not user_issue.strip():
            st.warning("Please describe your issue first.")
        else:
            results = get_legal_guidance(user_issue)
            guidance = personalize_guidance(user_issue, results)
            ai_guidance = None
            if use_ai and results:
                try:
                    with st.spinner(
                        "Preparing your personalized legal guidance..."
                    ):
                        ai_guidance = generate_ai_guidance(user_issue, results)
                
                except Exception as e:
                    print(f"AI Guidance Error: {type(e).__name__}")
                    print(f"Error code: {getattr(e, 'code', 'Unknown')}")
                    print(f"Error status: {getattr(e, 'status', 'Unknown')}")
                    st.warning(
                        "AI guidance is temporarily unavailable. "
                        "Showing standard legal guidance instead."
                    )

            st.session_state["legal_guidance_session"] = {
                "issue": user_issue,
                "results": results,
                "guidance": guidance,
                "ai_guidance": ai_guidance
            }

    saved_guidance = st.session_state["legal_guidance_session"]
    if saved_guidance is not None:
        original_issue = saved_guidance["issue"]
        results = saved_guidance["results"]
        guidance = saved_guidance["guidance"]
        ai_guidance = saved_guidance["ai_guidance"]   

        if guidance:
            st.markdown("### Your Personalized Legal Guidance")
            if ai_guidance:
                st.markdown(
                    "<div class='guidance-mode'>✦ AI-assisted legal guidance</div>",
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    "<div class='guidance-mode'>Standard legal guidance</div>",
                    unsafe_allow_html=True
                )  

            if guidance["urgent"]:
                st.error(
                    "Your description may indicate an immediate "
                    "safety concern. If you are in immediate danger "
                    "in India, call 112 or seek a safe location."
                )
            st.write(
                "Based on your description, these legal concerns may be relevant."
            )
            concerns_html = "".join(
                f'<span class="guidance-tag">{escape(concern)}</span>'
                for concern in guidance["concerns"]
            )
            st.markdown(
                f'<div class="guidance-tags">{concerns_html}</div>',
                unsafe_allow_html=True
            )
            
            if ai_guidance:
                with st.container(key="ai_guidance_response"):
                    st.markdown(ai_guidance)
            else:
                st.markdown(
                    "<h3 class='guidance-section-heading'>Understanding Your Situation</h3>",
                    unsafe_allow_html=True
                )
                st.write(guidance["introduction"])

            if ai_guidance:
                st.markdown(
                    "<h3 class='guidance-section-heading'>Legal References and Remedies</h3>",
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    "<h3 class='guidance-section-heading'>What You Can Do Next</h3>",
                    unsafe_allow_html=True
                )

            for number, right in enumerate(guidance["rights"], start=1):
                with st.container(border=True, key=f"guidance_right_{number}"):
                    st.markdown(
                        f"<div style='font-family: Georgia, serif; font-size: 21px; "
                        f"font-weight: bold; color: #702F46;'>"
                        f"{number}. {escape(right['title'])}</div>",
                        unsafe_allow_html=True
                    )
                    if not ai_guidance:
                        st.write(right["recommended_actions"])
                    
                    with st.expander("View legal rights and possible remedies."):
                        st.write(right["description"])
                        st.write(f"**Applicable Law:** {right['law']}")
                        st.write(
                            f"**Possible Remedies:** "
                            f"{right['possible_remedies']}"
                        )
                        if ai_guidance:
                            st.write(
                                f"**Recommended Actions:** "
                                f"{right['recommended_actions']}"
                            )
                        if right["source_url"]:
                            st.link_button(
                                "View Official Legal Source",
                                right["source_url"],
                                icon=":material/menu_book:"
                            )

            if not ai_guidance:
                st.markdown(
                    "<h3 class='guidance-section-heading'>A Moment to Reflect</h3>",
                    unsafe_allow_html=True
                )
                st.write("As you consider your next steps, think about this question:")
                st.markdown(
                    f"""
                        <div class="guidance-question">{escape(guidance["question"])}</div>
                """, unsafe_allow_html=True)
                st.caption(
                    "You don't need to answer here. This question is intended to help "
                    "you consider your situation and what support you may need."
                )

            if ai_guidance and use_ai:
                st.divider()
                with st.container(key="guidance_disclaimer"):
                    if ai_guidance:
                        st.caption(
                            "AI-assisted guidance may contain inaccuracies. Refer to the "
                            "official legal sources provided."
                        )
                    st.caption(
                        "This guidance is for educational purposes and is not a substitute "
                        "for professional legal advice. Eligibility, procedures and appropriate "
                        "next steps depend on the facts and applicable law."
                    )
                st.divider()
                st.markdown("### Have More Questions?")
                st.write(
                    "Ask follow-up questions to better understand your legal "
                    "rights and available options."
                )
                st.caption(
                    "Follow-up questions and relevant conversation context are processed "
                    "by Google Gemini. Avoid sharing personal or sensitive information."
                )

                for message in st.session_state["legal_chat_history"]:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])

                has_chat_history = bool(st.session_state["legal_chat_history"])
                with st.container(key="legal_chat_composer"):
                    with st.form(
                        "legal_followup_form",
                        clear_on_submit=True,
                        border=not has_chat_history
                    ):
                        if not has_chat_history:
                            st.markdown(
                                "<div class='followup-label'>Ask a follow-up question:</div>",
                                unsafe_allow_html=True
                            )

                        input_col, send_col = st.columns([1, 0.05], gap="small", vertical_alignment="center")
                        with input_col:
                            followup_question = st.text_input(
                                "Ask a follow-up question",
                                placeholder="Type your question here...",
                                label_visibility="collapsed"
                            )
                        with send_col:
                            submitted = st.form_submit_button(
                                ":material/send:",
                                help="Send Question"
                            )

                if submitted:
                    if not followup_question.strip():
                        st.warning("Please enter a question.")
                    else:
                        initial_context = [
                            {
                                "role": "user",
                                "content": original_issue
                            },
                            {
                                "role": "assistant",
                                "content": ai_guidance
                            }
                        ]
                        recent_history = st.session_state["legal_chat_history"][-8:]
                        conversation_context = (initial_context + recent_history)

                        try:
                            with st.spinner("Preparing your response..."):
                                answer = generate_followup_response(results, conversation_context, followup_question)
                            st.session_state["legal_chat_history"].extend([
                                {
                                    "role": "user",
                                    "content": followup_question
                                },
                                {
                                    "role": "assistant",
                                    "content": answer
                                }
                            ])
                            st.rerun()
                        except Exception as e:
                            print(f"Error details: {str(e)}")
                            print(f"Follow-up Error: {type(e).__name__}")
                            print(f"Error code: {getattr(e, 'code', 'Unknown')}")
                            st.warning(
                                "AI is temporarily unavailable. Please try your question again."
                            )

                if st.session_state["legal_chat_history"]:
                    if st.button("Clear Conversation", key="clear_conversation"):
                        st.session_state["legal_chat_history"] = []
                        st.rerun()

            st.markdown(
                "<h3 class='guidance-section-heading'>Need to Take Action?</h3>",
                unsafe_allow_html=True
            )
            st.write(
                "You can prepare a formal complaint based on your situation and "
                "review it before downloading."
            )
            suggested_type = suggest_complaint_type(results, original_issue)
            
            def open_complaint_generator():
                st.session_state["suggested_complaint_type"] = suggested_type
                st.session_state["complaint_issue"] = original_issue
                st.session_state["complaint_issue_recipient_pending"] = True
                st.session_state["page"] = "Complaint Generator"
            
            st.button(
                "Generate Complaint", 
                key="guidance_complaint", 
                on_click=open_complaint_generator
            )  

        else:
            st.info(
                "We need a little more information to identify which legal protections "
                "may apply to your situation."
            )
            st.markdown(
                "<h3 class='guidance-section-heading'>Help Us Understand Your Situation</h3>",
                unsafe_allow_html=True
            )
            st.write("You may find it helpful to describe:")
            st.markdown(
                "- Whether the issue relates to your workplace, home "
                "marriage, finances, property or personal safety. \n"
                "- What kind of behaviour or difficulty you are facing. \n"
                "- Whether the situation is ongoing."
            )
            st.caption(
                "You do not need to disclose names, addresses or other sensitive personal details."
            )

#Complaint generator page
elif page == "Complaint Generator":
    st.title("Complaint Generator")
    st.write(
        "Create a formal complaint based on your situation. "
        "You can review and edit it before downloading."
    )

    complaint_types = [
        "Workplace Sexual Harassment",
        "Workplace Discrimination or Unfair Treatment",
        "Maternity Leave or Maternity Benefits Denial",
        "Unequal Pay or Unpaid Wages",
        "Domestic Violence",
        "Economic Abuse or Financial Control",
        "Dowry Harassment",
        "Maintenance or Financial Support",
        "Marriage-Related Harassment or Cruelty",
        "Child Custody or Child-Related Concerns",
        "Property or Inheritance Rights Denial",
        "Stridhan or Personal Property Withholding",
        "Stalking, Threats or Intimidation",
        "Cyber Harassment or Online Abuse",
        "Sexual Assault or Physical Harassment"
    ]
    suggested_type = st.session_state.pop("suggested_complaint_type", None)
    if suggested_type in complaint_types:
        st.session_state["complaint_type_selection"] = suggested_type

    if "complaint_type_selection" not in st.session_state:
        st.session_state["complaint_type_selection"] = None

    complaint_type = st.selectbox(
        "Select complaint type:",
        complaint_types,
        index=None,
        placeholder="Choose a complaint type",
        key="complaint_type_selection"
    )
    if complaint_type is None:
        st.info("Please select a complaint type to continue.")
        st.stop()
    
    recipient_suggestions = {
        "Workplace Sexual Harassment": "Internal Committee (IC)",
        "Workplace Discrimination or Unfair Treatment": "HR Department",
        "Maternity Leave or Maternity Benefits Denial": "HR Department",
        "Unequal Pay or Unpaid Wages": "Employer / Labour Authority",
        "Domestic Violence": "Protection Officer",
        "Economic Abuse or Financial Control": "Protection Officer",
        "Dowry Harassment": "Station House Officer",
        "Maintenance or Financial Support": "Appropriate Family Court",
        "Marriage-Related Harassment or Cruelty": "Protection Officer / Police",
        "Child Custody or Child-Related Concerns": "Appropriate Family Court",
        "Property or Inheritance Rights Denial": "Legal Aid Authority",
        "Stridhan or Personal Property Withholding": "Police / Protection Officer",
        "Stalking, Threats or Intimidation": "Station House Officer",
        "Cyber Harassment or Online Abuse": "Cyber Crime Police",
        "Sexual Assault or Physical Harassment": "Station House Officer"
    }
    if "complaint_recipient" not in st.session_state:
        st.session_state["complaint_recipient"] = ""
    if st.session_state.pop("complaint_issue_recipient_pending", False):
        st.session_state["complaint_recipient"] = recipient_suggestions.get(complaint_type, "")
    
    name_col, recipient_col = st.columns(2, gap="medium")
    with name_col:
        name = st.text_input("Your Full Name")
    with recipient_col:
        recipient = st.text_input(
            "Recipient / Authority",
            placeholder="e.g., Station House Officer, Police Station",
            key="complaint_recipient"
        )

    transferred_issue = st.session_state.get("complaint_issue")
    if transferred_issue:
        st.session_state["complaint_incident_date"] = (extract_incident_date(transferred_issue))
        st.session_state["complaint_incident_location"] = (extract_incident_location(transferred_issue))
        st.session_state.pop("complaint_draft", None)

    if "complaint_incident_date" not in st.session_state:
        st.session_state["complaint_incident_date"] = None
    if "complaint_incident_location" not in st.session_state:
        st.session_state["complaint_incident_location"] = ""
    
    date_col, location_col = st.columns(2, gap="medium")
    with date_col:
        incident_date = st.date_input(
            "Date of Incident",
            key="complaint_incident_date",
            value=None,
            format="DD/MM/YYYY"
        )
    with location_col:
        incident_location = st.text_input(
            "Location of Incident",
            key="complaint_incident_location"
        )
    
    address = st.text_area("Your Address", height=70)

    if "complaint_description" not in st.session_state:
        st.session_state["complaint_description"] = ""
    
    transferred_issue = st.session_state.pop("complaint_issue", None)
    if transferred_issue is not None:
        st.session_state["complaint_description"] = transferred_issue

    description = st.text_area(
        "Describe What Happened",
        height=180,
        placeholder="Explain the incident clearly and factually...",
        key="complaint_description"
    )
    requested_action = st.text_area(
        "What Action Would You Like to Request?",
        height=100,
        placeholder="Describe the assistance or action you are seeking..."
    )

    if st.button("Generate Complaint", key="generate_complaint_btn"):
        if not all([name.strip(), address.strip(), recipient.strip(),
                    incident_location.strip(), description.strip()]):
            st.warning("Please complete the required details.")
        
        else:
            st.session_state["complaint_draft"] = generate_complaint(
                complaint_type, name, address, recipient, 
                incident_date.strftime("%d/%m/%Y") if incident_date else "Not specified",
                incident_location, description, requested_action
            )

    st.divider()
    st.subheader("Where to Submit Your Complaint")
    authority, instructions, notes = get_submission_guidance(complaint_type)
    with st.container(key="submission_card"):
        st.markdown(
            f"""
            <div class="submission-content">
                <div class="submission-section">
                    <div class="submission-label">⚖ Relevant Authority</div>
                    <p>{escape(authority)}</p>
                </div>
                <div class="submission-separator"></div>
                <div class="submission-section">
                    <div class="submission-label">▤ How to Submit</div>
                    <p>{escape(instructions)}</p>
                </div>
                <div class="submission-important">
                    <p>&#x1F6C8;<strong> Important:</strong> {escape(notes)}</p>
                </div>
            </div>
            """, unsafe_allow_html=True
        )
    
    if "complaint_draft" in st.session_state:
        st.subheader("Review Your Complaint")
        st.text_area(
            "Review and edit your complaint before downloading:",
            key="complaint_draft",
            height=350
        )
        st.download_button(
            "Download Complaint (.txt)",
            data=st.session_state["complaint_draft"],
            file_name="HerRights_Complaint.txt",
            mime="text/plain",
            icon=":material/download:",
            key="download_complaint"
        )
        st.info(
            "This is an editable complaint draft, not an official filing. "
            "Check the appropriate authority and submission requirements "
            "before using it."
        )

#Help and support page
elif page == "Help & Support":
    show_support()

#Footer
st.divider()

st.caption(
    "© HerRights | Women's Legal Rights Awareness Platform | "
    "For educational purposes only."
)