
import streamlit as st
from url_analyzer import analyze_url
from email_analyzer import analyze_email

# Page configuration
st.set_page_config(
    page_title="CyberShield | Security Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SCAN HISTORY ----------------

if "scan_history" not in st.session_state:
    st.session_state.scan_history = []

# ---------------- CUSTOM CSS ----------------

st.markdown("""

<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #101421, #171D2E);
    color: #E8ECF5;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #28344B;
}

[data-testid="stSidebar"] * {
    color: #E5EAF5;
}

/* Headings and text */
h1, h2, h3 {
    color: #F1F5FF !important;
}

p, label {
    color: #B8C4D9;
}

/* Text inputs */
.stTextInput input,
div[data-testid="stTextArea"] textarea {
    background-color: #202A3D !important;
    color: #FFFFFF !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
    caret-color: #60A5FA !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #AAB4C8 !important;
    opacity: 1 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #6366F1);
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border: 1px solid #93C5FD;
    color: white !important;
}

/* Dashboard cards */
.dashboard-card {
    background: linear-gradient(145deg, #202A3D, #1A2233);
    border: 1px solid #34435F;
    border-radius: 14px;
    padding: 22px;
    min-height: 135px;
    margin-bottom: 12px;
}

.card-label {
    color: #9CAEC8;
    font-size: 14px;
}

.card-value {
    color: #F1F5FF;
    font-size: 25px;
    font-weight: 700;
    margin-top: 12px;
}

.card-description {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 8px;
}

/* Scanner panel */
.scanner-panel {
    background: #1A2437;
    border: 1px solid #34435F;
    border-radius: 14px;
    padding: 24px;
    margin-top: 15px;
}

/* Divider */
hr {
    border-color: #34435F;
}
/* Hide Streamlit Top Header */
header[data-testid="stHeader"] {
    display: none !important;
}

/* Dashboard Top Spacing */
.block-container {
    padding-top: 1.5rem !important;
}

/* Trusted resources buttons */
div[data-testid="stLinkButton"] a {
    background: linear-gradient(90deg, #2563EB, #7C3AED) !important;
    color: #FFFFFF !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    text-decoration: none !important;
}

div[data-testid="stLinkButton"] a:hover {
    background: linear-gradient(90deg, #1D4ED8, #6D28D9) !important;
    color: #FFFFFF !important;
    border-color: #60A5FA !important;
}

/* Dark expander theme */
div[data-testid="stExpander"] details > summary {
    background: #202A3D !important;
    color: #E8ECF5 !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] details summary:hover {
    background-color: #293750 !important;
}

div[data-testid="stExpander"] details > summary * {
    color: #E8ECF5 !important;
    background: transparent !important;
}

div[data-testid="stExpander"] details[open] > summary {
    border-radius: 10px 10px 0 0 !important;
}

div[data-testid="stExpander"] details > div {
    background: #171F30 !important;
    color: #E8ECF5 !important;
    border: 1px solid #34435F !important;
    border-top: none !important;
}

/* Dark alert and recommendations */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div {
    background: #202E46 !important;
    color: #FFFFFF !important;
    border-color: #3B82F6 !important;
    border-radius: 10px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * {
    color: #FFFFFF !important;
}

</style>

""", unsafe_allow_html=True)




# ---------------- SIDEBAR ----------------

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


def open_url_scanner():
    st.session_state.page = "URL Scanner"


def open_page(page_name):

    navigation_options = {
        "Dashboard": "🏠 Dashboard",
        "URL Scanner": "🔍 URL Scanner",
        "Email Phishing Detector": "📧 Email Phishing Detector",
        "Awareness Center": "📚 Awareness Center",
        "Scan History": "📋 Scan History"
    }

    st.session_state.navigation = navigation_options[page_name]


with st.sidebar:

    # Sidebar Styling
    st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827, #17243A);
        border-right: 1px solid #263B60;
    }

    [data-testid="stSidebar"] h1 {
        color: #F1F5FF;
        font-size: 27px;
        font-weight: 800;
    }

    [data-testid="stSidebar"] .stRadio > div {
        gap: 8px;
    }

    [data-testid="stSidebar"] .stRadio label {
        background: #1E293B;
        border: 1px solid #334155;
        border-radius: 9px;
        padding: 10px 12px;
        transition: 0.2s ease;
    }

   [data-testid="stSidebar"] .stRadio label:has(input:checked) {
    background: #1D3B64 !important;
    border: 1px solid #3B82F6 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stRadio label:has(input:checked) p {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stRadio label:has(input:checked) div[data-testid="stMarkdownContainer"] {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stRadio label:has(input:checked) input {
    accent-color: #3B82F6 !important;
}

    [data-testid="stSidebar"] .stRadio label:hover {
        border-color: #60A5FA;
    }
    </style>
    """, unsafe_allow_html=True)

    # Brand Header
    st.markdown("# 🛡️ CyberShield")

    st.markdown(
        '<p style="color:#60A5FA; font-size:11px; '
        'font-weight:700; letter-spacing:2px;">'
        'CYBERSECURITY PLATFORM</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Navigation
    st.markdown(
        '<p style="color:#94A3B8; font-size:12px; '
        'font-weight:700; letter-spacing:1px;">'
        'MAIN NAVIGATION</p>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "🔍 URL Scanner",
            "📧 Email Phishing Detector",
            "📚 Awareness Center",
            "📋 Scan History"
        ],
        key="navigation",
        label_visibility="collapsed",
        format_func=lambda x: x
    )

    # Convert selected navigation label to page name
    page = page.split(" ", 1)[1]

    st.divider()

    # Platform Information
    st.markdown(
        """
        <div style="
            background:#1E293B;
            border:1px solid #334155;
            border-radius:10px;
            padding:14px;
        ">
            <p style="color:#60A5FA; font-size:12px;
                      font-weight:700; margin-bottom:8px;">
                PLATFORM INFO
            </p>
            <p style="color:#CBD5E1; font-size:12px;
                      margin-bottom:5px;">
                Phishing Detection & Awareness
            </p>
            <p style="color:#64748B; font-size:11px;
                      margin-bottom:0;">
                Version 1.0 | Development
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #17243A, #263B60);
            border: 1px solid #3B82F6;
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 25px;
        ">
            <div style="color:#93C5FD; font-size:13px;
                        font-weight:700; letter-spacing:2px;">
                CYBERSECURITY PROTECTION PLATFORM
            </div>
            <h1 style="color:#FFFFFF; margin:12px 0;">
                Welcome to CyberShield 🛡️
            </h1>
            <p style="color:#CBD5E1; font-size:16px;">
                Your security workspace for identifying potential
                phishing threats and understanding online risks.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Dashboard Statistics

    total_scans = len(st.session_state.scan_history)

    url_scans = sum(
        1 for scan in st.session_state.scan_history
        if scan.get("type", "URL Scan") == "URL Scan"
    )

    email_scans = sum(
        1 for scan in st.session_state.scan_history
        if scan.get("type") == "Email Scan"
    )

    st.subheader("📊 Security Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">ACTIVE MODULES</div>
            <div class="card-value">02</div>
            <div class="card-description">
                URL Scanner & Email Detector
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">TOTAL SCANS</div>
            <div class="card-value">{total_scans}</div>
            <div class="card-description">
                URL and Email analyses
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">DETECTION ENGINE</div>
            <div class="card-value">Active</div>
            <div class="card-description">
                Rule-based analysis system
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("📈 Scan Activity")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🔗 URL Scans", url_scans)

    with col2:
        st.metric("📧 Email Scans", email_scans)

    st.divider()

    st.subheader("🛡️ Security Tools")

    tool_col1, tool_col2 = st.columns(2)

    with tool_col1:

        st.markdown("""
        <div class="dashboard-card">
            <div class="card-value">🔍 URL Scanner</div>
            <div class="card-description">
                Analyze website URLs and identify
                potentially suspicious indicators.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open URL Scanner →",
            on_click=open_page,
            args=("URL Scanner",),
            use_container_width=True
        )


    with tool_col2:

        st.markdown("""
        <div class="dashboard-card">
            <div class="card-value">📧 Email Phishing Detector</div>
            <div class="card-description">
                Examine email content and identify
                potential phishing indicators.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Email Detector →",
            on_click=open_page,
            args=("Email Phishing Detector",),
            use_container_width=True
        )

    tool_col3, tool_col4 = st.columns(2)

    with tool_col3:

        st.markdown("""
        <div class="dashboard-card">
            <div class="card-value">📚 Awareness Center</div>
            <div class="card-description">
                Explore trusted cybersecurity resources
                and phishing protection guidance.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Explore Resources →",
            on_click=open_page,
            args=("Awareness Center",),
            use_container_width=True
        )

    with tool_col4:

        st.markdown("""
        <div class="dashboard-card">
            <div class="card-value">📋 Scan History</div>
            <div class="card-description">
                Review previous URL and Email scans
                and their security results.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "View Scan History →",
            on_click=open_page,
            args=("Scan History",),
            use_container_width=True
        )

    st.divider()

    st.caption(
        "CyberShield | Phishing Detection & Awareness Platform"
    )


# ---------------- URL SCANNER ----------------

elif page == "URL Scanner":

    st.title("🔍 URL Security Scanner")

    st.write(
        "Analyze website URLs to identify suspicious "
        "patterns and potential phishing indicators."
    )

    st.markdown(
        '<div class="scanner-panel">',
        unsafe_allow_html=True
    )

    with st.form("url_analysis_form"):

        url = st.text_input(
            "Website URL",
            placeholder="https://example.com"
        )

        submitted = st.form_submit_button(
            "🔍 Analyze URL",
            use_container_width=True
        )

    st.markdown("</div>", unsafe_allow_html=True)

    if submitted:

        if not url.strip():
            st.warning("Please enter a URL first.")

      
        else:
            result = analyze_url(url)

                       # Save URL scan to history
            st.session_state.scan_history.append({
                "type": "URL Scan",
                "url": url,
                "risk": result["risk"],
                "score": result["score"],
                "time": __import__("datetime").datetime.now().strftime(
                    "%d-%m-%Y %I:%M:%S %p"
                )
            })

            st.divider()


            st.divider()

            st.subheader("Analysis Results")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Risk Score",
                    result["score"]
                )

            with col2:

                risk = result["risk"]

                if risk == "Low":
                    risk_color = "#22C55E"
                    risk_icon = "🟢"

                elif risk == "Medium":
                    risk_color = "#F59E0B"
                    risk_icon = "🟠"

                elif risk == "High":
                    risk_color = "#EF4444"
                    risk_icon = "🔴"

                else:
                    risk_color = "#94A3B8"
                    risk_icon = "⚪"

                st.markdown(f"""
                <div style="
                    background: #202A3D;
                    border: 1px solid {risk_color};
                    border-radius: 12px;
                    padding: 14px;
                ">
                    <div style="color: #9CAEC8; font-size: 14px;">
                        Risk Level
                    </div>
                    <div style="
                        color: {risk_color};
                        font-size: 25px;
                        font-weight: bold;
                        margin-top: 8px;
                    ">
                        {risk_icon} {risk}
                    </div>
                </div>
                """, unsafe_allow_html=True)

           
           
            st.subheader("🔎 Detailed Security Analysis")

            for index, detail in enumerate(result["details"], start=1):

                with st.expander(f"{index}. {detail['indicator']}"):

                    st.markdown(
    '<span style="color:#60A5FA; font-weight:700;">🔎 Why was this detected?</span>',
    unsafe_allow_html=True
)

                    st.write(detail["explanation"])

                    st.markdown(
    '<span style="color:#A78BFA; font-weight:700;">🛡️ Recommended Action</span>',
    unsafe_allow_html=True
)

                    st.markdown(
                        f"""
                        <div style="
                            background:#202A3D;
                            border:1px solid #34435F;
                            border-left:4px solid #6366F1;
                            border-radius:9px;
                            padding:14px;
                            color:#E8ECF5;
                        ">
                            {detail["recommendation"]}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.caption(
                        f"Risk Score Contribution: +{detail['points']}"
                    )


            st.markdown("""
            <div style="
                background-color: #17243A;
                border: 1px solid #3B82F6;
                border-left: 5px solid #60A5FA;
                border-radius: 10px;
                padding: 18px;
                color: #E2E8F0;
                font-size: 15px;
                line-height: 1.6;
            ">
                <strong style="color: #FFFFFF; font-size: 17px;">
                    🛡️ Important Security Notice
                </strong>
                <br><br>
                This is a preliminary rule-based assessment.
                It does not guarantee that a website is safe or malicious.
            </div>
            """, unsafe_allow_html=True)







# ---------------- AWARENESS CENTER ----------------

elif page == "Email Phishing Detector":

    st.title("📧 Email Phishing Detector")

    st.write(
        "Analyze suspicious emails to identify potential "
        "phishing indicators and security risks."
    )

    st.divider()

    st.subheader("📩 Email Analysis")

    with st.form("email_analysis_form"):

        email_text = st.text_area(
            "Paste Email Content",
            placeholder=(
                "Paste the email message here...\n\n"
                "Example: Your account requires verification..."
            ),
            height=250
        )

        submitted = st.form_submit_button(
            "🔍 Analyze Email",
            use_container_width=True
        )

    if submitted:

        if not email_text.strip():

            st.warning("Please paste an email message first.")

        else:

            result = analyze_email(email_text)
                        # Save email scan to history
            st.session_state.scan_history.append({
                "type": "Email Scan",
                "url": "Email Analysis",
                "risk": result["risk"],
                "score": result["score"],
                "time": __import__("datetime").datetime.now().strftime(
                    "%d-%m-%Y %I:%M:%S %p"
                )
            })

            st.divider()

            st.subheader("📊 Email Analysis Results")

            st.metric(
                "Risk Score",
                result["score"]
            )

            st.write("Risk Level:", result["risk"])

            st.subheader("🔎 Detected Indicators")

            
            for index, detail in enumerate(
                result["details"], start=1
            ):

                with st.expander(
                    f"{index}. {detail['indicator']}"
                ):

                    st.markdown(
                        '<p style="color:#60A5FA; font-weight:700; font-size:16px;">'
                        'Why was this detected?</p>',
                        unsafe_allow_html=True
                    )

                    st.write(detail["explanation"])

                    st.markdown(
                        '<p style="color:#A78BFA; font-weight:700; font-size:16px;">'
                        'Detected Content</p>',
                        unsafe_allow_html=True
                    )

                    st.write(detail["matches"])

                    st.markdown(
                        '<p style="color:#60A5FA; font-weight:700; font-size:16px;">'
                        'Recommended Action</p>',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div style="
                            background: #202A3D;
                            border: 1px solid #34435F;
                            border-left: 4px solid #6366F1;
                            border-radius: 9px;
                            padding: 14px;
                            color: #E8ECF5;
                            line-height: 1.6;
                        ">
                            {detail["recommendation"]}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )


           

            
            st.subheader("🔗 Extracted Links")

            if result["links"]:

                for link in result["links"]:

                    st.markdown(
                        f'<span style="color:#60A5FA;">URL:</span> '
                        f'{link["url"]}',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f'<span style="color:#F59E0B;">Risk Level:</span> '
                        f'{link["risk"]}',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f'<span style="color:#A78BFA;">URL Risk Score:</span> '
                        f'{link["score"]}',
                        unsafe_allow_html=True
                    )

                    if link["findings"]:

                        st.markdown(
                            '<span style="color:#38BDF8;">Detected Indicators:</span>',
                            unsafe_allow_html=True
                        )

                        for finding in link["findings"]:
                            st.write(f"• {finding}")

                    st.divider()

            else:

                st.info("No links were found in this email.")

            st.warning(
                "This is a preliminary rule-based analysis. "
                "It cannot guarantee whether an email is safe "
                "or malicious. Verify suspicious messages "
                "through official channels."
            )

# ---------------- AWARENESS CENTER ----------------

elif page == "Awareness Center":

    st.title("🛡️ Cybersecurity Awareness Center")

    st.write(
        "Explore cybersecurity threats, protection "
        "guidance, and trusted security resources."
    )

    st.divider()

    st.subheader("🎣 What is Phishing?")

    st.write(
        "Phishing is a type of cyberattack in which "
        "attackers impersonate trusted organizations "
        "or individuals to trick people into revealing "
        "sensitive information."
    )

    st.markdown("**Common examples of phishing include:**")

    st.markdown(
        """
        - Fake emails pretending to be from banks.
        - Messages containing suspicious links.
        - Fake login pages designed to steal credentials.
        - Fraudulent messages claiming urgent account problems.
        """
    )

    st.info(
        "Remember: Always verify unexpected requests "
        "before sharing personal or account information."
    )
    st.divider()

    st.subheader("🚩 Common Signs of Phishing")

    st.write(
        "Learn to recognize warning signs that may "
        "indicate a phishing attempt."
    )

    phishing_signs = [
        (
            "⚠️ Urgent or Threatening Messages",
            "Messages that pressure you to act immediately "
            "or threaten account suspension."
        ),
        (
            "🔗 Suspicious Links",
            "Links that use unusual domains or imitate "
            "legitimate websites."
        ),
        (
            "📧 Unexpected Emails",
            "Emails from unknown senders requesting "
            "personal or confidential information."
        ),
        (
            "🔐 Requests for Sensitive Information",
            "Messages asking for passwords, verification "
            "codes, or financial details."
        ),
        (
            "✍️ Unusual Language",
            "Unexpected spelling mistakes, strange wording, "
            "or unfamiliar communication styles."
        )
    ]

    for sign, explanation in phishing_signs:

        with st.expander(sign):
            st.write(explanation)
            

    st.subheader("🌐 Online Safety Tips")

    st.write(
        "Follow these practical steps to improve "
        "your safety while using the internet."
    )

    safety_tips = [
        (
            "🔑 Use Strong and Unique Passwords",
            "Create different passwords for different "
            "accounts and avoid sharing them."
        ),
        (
            "🔐 Enable Two-Factor Authentication",
            "Add an extra verification step to protect "
            "your important accounts."
        ),
        (
            "🔗 Verify Links Before Clicking",
            "Check website addresses carefully before "
            "opening links."
        ),
        (
            "🔄 Keep Software Updated",
            "Install security updates for your operating "
            "system, browser, and applications."
        ),
        (
            "📱 Avoid Untrusted Downloads",
            "Download applications and files only from "
            "official and trusted sources."
        ),
        (
            "🛡️ Protect Personal Information",
            "Avoid sharing sensitive information with "
            "unknown people or websites."
        )
    ]

    for tip, explanation in safety_tips:

        with st.expander(tip):
            st.write(explanation)
            

    st.subheader("🕵️ Lesser-Known Cyber Threats")

    st.write(
        "Explore cyber threats that are less commonly "
        "understood but can affect online privacy and security."
    )

    cyber_threats = [
        (
            "🔐 Session Hijacking",
            "What is it?",
            "An attack where someone gains unauthorized access "
            "to an active user session.",
            "Warning Signs",
            "Unexpected account activity or unfamiliar logged-in devices.",
            "Potential Impact",
            "Unauthorized access to personal accounts and information.",
            "How to Protect Yourself",
            "Use HTTPS websites, enable MFA, avoid shared devices, "
            "and log out after using public computers."
        ),
        (
            "🌐 DNS Spoofing",
            "What is it?",
            "A technique that redirects users from a legitimate "
            "website to a fraudulent destination.",
            "Warning Signs",
            "Unexpected redirects, unusual website addresses, "
            "or browser security warnings.",
            "Potential Impact",
            "Exposure to fake websites and possible information theft.",
            "How to Protect Yourself",
            "Use trusted networks, keep devices updated, "
            "and pay attention to browser security warnings."
        ),
        (
            "📱 Quishing (QR Code Phishing)",
            "What is it?",
            "A phishing technique that uses QR codes to direct "
            "people to deceptive websites.",
            "Warning Signs",
            "Unexpected QR codes asking you to log in or provide information.",
            "Potential Impact",
            "Exposure to fraudulent websites and credential theft.",
            "How to Protect Yourself",
            "Verify the source of QR codes and inspect the destination "
            "before proceeding."
        ),
        (
            "🧩 Malicious Browser Extensions",
            "What is it?",
            "Browser add-ons that misuse permissions or collect "
            "information without proper authorization.",
            "Warning Signs",
            "Unexpected browser changes, unfamiliar extensions, "
            "or unusual browsing behavior.",
            "Potential Impact",
            "Privacy risks and exposure of browsing information.",
            "How to Protect Yourself",
            "Install extensions only from trusted stores and "
            "review their permissions."
        ),
        (
            "📲 SIM Swapping",
            "What is it?",
            "A fraud technique in which someone improperly transfers "
            "a victim's phone number to another SIM.",
            "Warning Signs",
            "Unexpected loss of mobile service or unusual account alerts.",
            "Potential Impact",
            "Unauthorized access to accounts that rely on SMS verification.",
            "How to Protect Yourself",
            "Contact your mobile provider about account protections "
            "and use authenticator-based MFA where available."
        ),
        (
            "🔑 OAuth Consent Phishing",
            "What is it?",
            "A deceptive request that tricks users into granting "
            "unnecessary permissions to an application.",
            "Warning Signs",
            "Unexpected permission requests or unfamiliar application names.",
            "Potential Impact",
            "Unauthorized access to information or connected services.",
            "How to Protect Yourself",
            "Review app permissions carefully and only approve "
            "applications from trusted developers."
        )
    ]

    for threat in cyber_threats:

        with st.expander(threat[0]):

            st.markdown("##### 🔎 What is it?")
            st.info(threat[2])

            st.markdown("##### 🚩 Warning Signs")
            st.warning(threat[4])

            st.markdown("##### ⚠️ Potential Impact")
            st.write(threat[6])

            st.markdown("##### 🛡️ How to Protect Yourself")
            st.success(threat[8])

    st.divider()

    st.subheader("🛡️ Your Cyber Safety Guide")

    st.write(
        "Build safer digital habits with these essential "
        "cybersecurity practices."
    )

    safety_guide = [
        (
            "🔐 Account Security & 2FA",
            "Use strong, unique passwords, enable multi-factor "
            "authentication, and review active account sessions."
        ),
        (
            "🌐 Safe Browsing Practices",
            "Check website addresses, use secure connections, "
            "and avoid suspicious downloads."
        ),
        (
            "📧 Email & Message Protection",
            "Verify unexpected messages through official channels "
            "and avoid sharing verification codes."
        ),
        (
            "📱 Mobile Device Security",
            "Keep your phone updated, use a screen lock, "
            "and install apps from official stores."
        ),
        (
            "🔒 Privacy & Personal Information",
            "Limit the personal information you share online "
            "and review privacy settings regularly."
        ),
        (
            "🧠 Recognizing Social Engineering",
            "Be cautious of people creating urgency, fear, "
            "or pressure to make you reveal information."
        )
    ]

    for guide, explanation in safety_guide:

        with st.expander(guide):
            st.write(explanation)
    st.divider()

    st.subheader("🚨 What To Do If You Suspect Phishing")

    st.write(
        "If you receive a suspicious email, message, "
        "or link, follow these safety steps."
    )

    response_steps = [
        (
            "1. Do Not Click Suspicious Links",
            "Avoid opening unexpected links or downloading "
            "unknown attachments."
        ),
        (
            "2. Do Not Share Sensitive Information",
            "Never provide passwords, verification codes, "
            "or financial details through suspicious messages."
        ),
        (
            "3. Verify Through Official Channels",
            "Contact the organization using its official "
            "website or verified contact details."
        ),
        (
            "4. Report the Suspicious Message",
            "Use the reporting options available in your "
            "email or messaging application."
        ),
        (
            "5. Secure Your Account",
            "If you shared account information, change your "
            "password through the official website and review "
            "your account security settings."
        )
    ]

    for step, explanation in response_steps:

        with st.expander(step):
            st.write(explanation)

    st.divider()

    
    st.subheader("📚 Trusted Cybersecurity Resources")

    st.write(
        "Explore reliable cybersecurity organizations "
        "and their educational resources."
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🔎 APWG")
            st.write("Phishing research reports and emerging trends.")
            st.link_button(
                "Explore APWG Reports",
                "https://docs.apwg.org/reports/apwg_trends_report_q3_2026.pdf"
            )

        with st.container(border=True):
            st.markdown("### 🌐 Google Safe Browsing")
            st.write("Learn how Google identifies unsafe websites.")
            st.link_button(
                "Explore Google Safe Browsing",
                "https://support.google.com/transparencyreport/answer/7380435"
            )

    with col2:
        with st.container(border=True):
            st.markdown("### 📧 Microsoft Security Guidance")
            st.write("Learn about phishing and email protection.")
            st.link_button(
                "Read Microsoft Guidance",
                "https://learn.microsoft.com/en-us/windows/security/threat-protection/intelligence/phishing"
            )

        with st.container(border=True):
            st.markdown("### 📊 Microsoft Security Blog")
            st.write("Explore cybersecurity research and updates.")
            st.link_button(
                "Explore Latest Research",
                "https://www.microsoft.com/en-us/security/blog/"
            )

    st.caption(
        "Resources are provided by external organizations. "
        "Their content and updates are managed by those sources."
    )
    st.caption(
        "Resources are provided by external organizations. "
        "Their content and updates are managed by those sources."
    )


# ---------------- SCAN HISTORY ----------------

elif page == "Scan History":

    st.title("📋 Scan History")

    st.write(
        "View your previous URL and Email security scans."
    )

    st.divider()

    st.metric(
        "📊 Total Scans",
        len(st.session_state.scan_history)
    )

    url_count = sum(
        1 for scan in st.session_state.scan_history
        if scan.get("type", "URL Scan") == "URL Scan"
    )

    email_count = sum(
        1 for scan in st.session_state.scan_history
        if scan.get("type") == "Email Scan"
    )

    col1, col2 = st.columns(2)

    col1.metric("🔗 URL Scans", url_count)
    col2.metric("📧 Email Scans", email_count)

    st.divider()

    st.subheader("📊 Risk Summary")

    low_count = sum(
        1 for scan in st.session_state.scan_history
        if scan["risk"] == "Low"
    )

    medium_count = sum(
        1 for scan in st.session_state.scan_history
        if scan["risk"] == "Medium"
    )

    high_count = sum(
        1 for scan in st.session_state.scan_history
        if scan["risk"] == "High"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("🟢 Low Risk", low_count)
    col2.metric("🟠 Medium Risk", medium_count)
    col3.metric("🔴 High Risk", high_count)

    st.divider()

    st.subheader("📁 Scan Records")

    filter_type = st.selectbox(
        "Filter Scans",
        [
            "All Scans",
            "URL Scans",
            "Email Scans"
        ]
    )

    filtered_history = []

    for scan in st.session_state.scan_history:

        scan_type = scan.get("type", "URL Scan")

        if filter_type == "All Scans":
            filtered_history.append(scan)

        elif filter_type == "URL Scans" and scan_type == "URL Scan":
            filtered_history.append(scan)

        elif filter_type == "Email Scans" and scan_type == "Email Scan":
            filtered_history.append(scan)

    if filtered_history:

        for index, scan in enumerate(
            reversed(filtered_history),
            start=1
        ):

            scan_type = scan.get("type", "URL Scan")

            with st.expander(
                f"{index}. {scan_type} — {scan['risk']} Risk"
            ):

                st.write("Scan Type:", scan_type)

                if scan_type == "URL Scan":
                    st.write("Scanned URL:", scan["url"])
                else:
                    st.write("Scan Details:", "Email Analysis")

                st.write("Risk Level:", scan["risk"])
                st.write("Risk Score:", scan["score"])
                st.write("Scan Date & Time:", scan["time"])

    else:

        st.info("No scans found for this filter.")

    st.divider()

    if st.button("🗑️ Clear Scan History"):

        st.session_state.scan_history = []

        st.rerun()