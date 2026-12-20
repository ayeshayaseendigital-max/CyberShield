# 🛡️ CyberShield – Phishing Detection & Awareness Platform

CyberShield is a Python-based cybersecurity awareness platform built with Streamlit. It helps users identify suspicious URLs and potentially fraudulent emails through rule-based analysis while promoting safer online practices.

## 🚀 Key Features

### 🔎 URL Scanner
- Analyzes URLs for suspicious patterns and risk indicators.
- Identifies potentially unsafe characteristics.
- Displays risk levels, detailed findings, and recommended actions.

### 📧 Email Phishing Detector
- Examines email subject lines and content for common phishing indicators.
- Extracts URLs found in email content.
- Provides a risk assessment with explanations.

### 📚 Cybersecurity Awareness Center
- Explains phishing and common cyber threats.
- Highlights warning signs and online safety practices.
- Provides trusted cybersecurity learning resources.

### 📊 Scan History
- Records URL and email scan results during the active session.
- Displays scan summaries and risk levels.
- Allows filtering by scan type.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly

## 📸 Project Screenshots

Explore the screenshots in the [`screenshots`](screenshots/) folder to see CyberShield's interface and features.

## ⚙️ Run Locally

1. Clone this repository:

   ```bash
   git clone https://github.com/ayeshayaseendigital-max/CyberShield.git
   ```

2. Open the project folder:

   ```bash
   cd CyberShield
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## ⚠️ Limitations

CyberShield currently uses rule-based detection techniques. It does not connect to a live threat-intelligence service or guarantee that a URL or email is safe. Scan history is stored for the active session and may reset when the session ends.

## 🎯 Project Objective

The goal of CyberShield is to make basic phishing detection more accessible and improve users' awareness of common online threats through an interactive platform.

---

**Developed as a cybersecurity portfolio project.**
