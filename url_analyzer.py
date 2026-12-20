
import re
import ipaddress
from urllib.parse import urlparse, unquote

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co",
    "is.gd", "cutt.ly", "rb.gy"
}


def analyze_url(url):
    findings = []
    risk_score = 0

    
    # Normalize and validate URL
    url = url.strip()

    if not url:
        return {
            "score": 0,
            "risk": "Invalid URL",
            "findings": ["Please enter a URL."]
        }

    normalized_url = (
        url if "://" in url else "https://" + url
    )

    try:
        parsed = urlparse(normalized_url)
        hostname = (parsed.hostname or "").lower()

        # Check supported schemes
        if parsed.scheme not in ("http", "https"):
            raise ValueError("Unsupported URL scheme")

        # Validate hostname and port
        port = parsed.port

        if not hostname:
            raise ValueError("Missing hostname")

        # Check whether hostname is an IP address
        try:
            ipaddress.ip_address(hostname)
            is_valid_host = True

        except ValueError:
            # Validate domain hostname
            try:
                ascii_hostname = hostname.encode("idna").decode("ascii")
            except UnicodeError:
                ascii_hostname = ""

            domain_pattern = (
                r"(?:[a-z0-9](?:[a-z0-9-]{0,61}"
                r"[a-z0-9])?\.)*"
                r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
            )

            is_valid_host = (
                bool(ascii_hostname)
                and len(ascii_hostname) <= 253
                and bool(re.fullmatch(domain_pattern, ascii_hostname))
            )

        if not is_valid_host:
            raise ValueError("Invalid hostname")

        decoded_url = unquote(url)

    except ValueError:
        return {
            "score": 0,
            "risk": "Invalid URL",
            "findings": ["URL format is invalid or unsupported."]
        }

    # 2. IP address detection
    try:
        ipaddress.ip_address(hostname)
        findings.append("Domain uses an IP address instead of a domain name.")
        risk_score += 2
    except ValueError:
        pass

    # 3. URL length
    if len(url) > 100:
        findings.append("URL is unusually long.")
        risk_score += 1

  
    # 4. Subdomain analysis
    try:
        ipaddress.ip_address(hostname)
        is_ip_address = True
    except ValueError:
        is_ip_address = False

    if not is_ip_address and len(hostname.split(".")) > 3:
        findings.append("URL contains multiple subdomains.")
        risk_score += 1

       # 5. User information in URL
    if parsed.username is not None or parsed.password is not None:
        findings.append(
            "URL contains embedded user information."
        )
        risk_score += 2

       # 6. URL shortener detection
    if any(
        hostname == domain or hostname.endswith("." + domain)
        for domain in SHORTENERS
    ):
        findings.append(
            "URL uses a known shortening service."
        )
        risk_score += 1


    # 7. Encoded characters
    if re.search(r"%[0-9a-fA-F]{2}", url):
        findings.append("URL contains encoded characters.")
        risk_score += 1
   
    # 8. Suspicious keywords
    keywords = [
        "login", "verify", "account",
        "password", "secure", "update"
    ]

    url_content = unquote(
        parsed.path + "?" + parsed.query
    ).lower()

    matched_keywords = []

    for keyword in keywords:
        pattern = rf"\b{re.escape(keyword)}\b"

        if re.search(pattern, url_content):
            matched_keywords.append(keyword)

    if matched_keywords:
        findings.append(
            "URL contains suspicious keywords: "
            + ", ".join(matched_keywords)
        )
        risk_score += 1

    # 9. HTTPS indicator
    if parsed.scheme != "https":
        findings.append("URL does not use HTTPS.")
        risk_score += 1

    # Risk classification
    if risk_score >= 5:
        risk = "High"
    elif risk_score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

   
    if not findings:
        findings.append("No basic suspicious indicators detected.")

    # Explain each detected indicator
    details = []

    for finding in findings:

        if finding == "Domain uses an IP address instead of a domain name.":
            explanation = (
                "The website uses a numerical IP address "
                "instead of a regular domain name."
            )
            recommendation = (
                "Verify the destination carefully before interacting with it."
            )
            points = 2

        elif finding == "URL is unusually long.":
            explanation = (
                "The URL is longer than the configured threshold. "
                "Long URLs can sometimes hide complicated destinations."
            )
            recommendation = (
                "Check the complete URL and verify its destination."
            )
            points = 1

        elif finding == "URL contains multiple subdomains.":
            explanation = (
                "The hostname contains several subdomain levels. "
                "This can sometimes make a destination harder to recognize."
            )
            recommendation = (
                "Check the actual registered domain carefully."
            )
            points = 1

        elif finding == "URL contains embedded user information.":
            explanation = (
                "The URL contains username or password information "
                "before the hostname. This can make the actual destination "
                "misleading."
            )
            recommendation = (
                "Avoid opening the URL until its destination is verified."
            )
            points = 2

        elif finding == "URL uses a known shortening service.":
            explanation = (
                "The URL uses a shortening service that hides "
                "the original destination."
            )
            recommendation = (
                "Verify the final destination before visiting the link."
            )
            points = 1

        elif finding == "URL contains encoded characters.":
            explanation = (
                "The URL contains percent-encoded characters. "
                "Encoding is common in legitimate URLs too, "
                "but can make a URL harder to read."
            )
            recommendation = (
                "Review the decoded URL and check its destination."
            )
            points = 1

        
        elif finding.startswith(
            "URL contains suspicious keywords:"
        ):
            explanation = (
                "The URL contains one or more words sometimes "
                "associated with account access or verification. "
                "These words can also appear on legitimate websites."
            )
            recommendation = (
                "Verify the website and its purpose before "
                "entering sensitive information."
            )
            points = 1

            explanation = (
                "The URL contains a keyword sometimes associated "
                "with account access or verification pages. "
                "Legitimate websites may use these words too."
            )
            recommendation = (
                "Check whether the website and requested action are genuine."
            )
            points = 1

        elif finding == "URL does not use HTTPS.":
            explanation = (
                "The connection does not use HTTPS encryption. "
                "This does not prove the website is malicious."
            )
            recommendation = (
                "Avoid entering sensitive information over an unencrypted connection."
            )
            points = 1

        else:
            explanation = (
                "No specific explanation is available for this finding."
            )
            recommendation = (
                "Verify the URL before interacting with it."
            )
            points = 0

        details.append({
            "indicator": finding,
            "explanation": explanation,
            "recommendation": recommendation,
            "points": points
        })

    return {
        "score": risk_score,
        "risk": risk,
        "findings": findings,
        "details": details
    }


if __name__ == "__main__":
    test_url = "http://192.168.1.1/login"

    result = analyze_url(test_url)

    print("\nCyberShield URL Analysis")
    print("-----------------------")
    print("Risk Level:", result["risk"])
    print("Risk Score:", result["score"])

    for finding in result["findings"]:
        print("-", finding)
