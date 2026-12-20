
import re
from urllib.parse import urlparse

from url_analyzer import analyze_url


URGENT_PHRASES = [
    "urgent",
    "immediately",
    "act now",
    "account suspended",
    "account will be blocked",
    "limited time",
    "final warning",
    "action required"
]

SENSITIVE_REQUESTS = [
    "password",
    "one-time password",
    "otp",
    "pin",
    "bank details",
    "credit card",
    "account number",
    "verification code"
]


def analyze_email(email_text):

    if not email_text or not email_text.strip():
        return {
            "score": 0,
            "risk": "Invalid Email",
            "findings": [],
            "details": [],
            "links": []
        }

    email_text = email_text.strip()
    email_lower = email_text.lower()

    score = 0
    findings = []
    details = []

    # 1. Check urgent language
    matched_urgent = [
        phrase for phrase in URGENT_PHRASES
        if phrase in email_lower
    ]

    if matched_urgent:
        score += 1

        findings.append(
            "Urgent or pressure-based language detected."
        )

        details.append({
            "indicator": "Urgent Language",
            "explanation": (
                "The email uses language that may pressure "
                "the reader into acting quickly."
            ),
            "recommendation": (
                "Do not rush. Verify the message through "
                "the organization's official website or contact."
            ),
            "matches": ", ".join(matched_urgent)
        })

    # 2. Check sensitive information requests
    matched_sensitive = [
        phrase for phrase in SENSITIVE_REQUESTS
        if phrase in email_lower
    ]

    if matched_sensitive:
        score += 2

        findings.append(
            "Request for sensitive information detected."
        )

        details.append({
            "indicator": "Sensitive Information Request",
            "explanation": (
                "The email mentions information such as "
                "passwords, OTPs or banking details."
            ),
            "recommendation": (
                "Never share passwords, OTPs or PINs through "
                "email or unverified links."
            ),
            "matches": ", ".join(matched_sensitive)
        })

    # 3. Extract links
    links = re.findall(
        r'https?://[^\s<>"\']+|www\.[^\s<>"\']+',
        email_text
    )

    links = list(dict.fromkeys(links))

    link_results = []

    for link in links:

        clean_link = link.rstrip(".,;!?)")

        if clean_link.startswith("www."):
            clean_link = "https://" + clean_link

        result = analyze_url(clean_link)

        link_results.append({
            "url": clean_link,
            "risk": result["risk"],
            "score": result["score"],
            "findings": result["findings"]
        })

    suspicious_links = [
        link for link in link_results
        if link["risk"] in ["Medium", "High", "Invalid URL"]
    ]

    if suspicious_links:
        score += 2

        findings.append(
            "Potentially suspicious link indicators detected."
        )

        details.append({
            "indicator": "Suspicious Links",
            "explanation": (
                "One or more email links triggered indicators "
                "in the URL Scanner."
            ),
            "recommendation": (
                "Do not open suspicious links. Visit the "
                "official website directly instead."
            ),
            "matches": str(len(suspicious_links))
        })

    # 4. Final risk classification
    if score >= 4:
        risk = "High"
    elif score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    if not findings:
        findings.append(
            "No basic suspicious email indicators detected."
        )

    return {
        "score": score,
        "risk": risk,
        "findings": findings,
        "details": details,
        "links": link_results
    }
