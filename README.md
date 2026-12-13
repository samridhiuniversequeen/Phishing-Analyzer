# Phishing URL Analyzer 🔍
The Phishing URL Analyzer is a Python based command line project that checks URLs for suspicious indicators such as HTTP connections, IP addresses, suspicious keywords, special characters, excessive length, and too many subdomains.

## Overview
The **Phishing URL Analyzer** is a Python based command line tool that analyzes URLs and identifies potentially suspicious characteristics using predefined security indicators.

It calculates a risk score and classifies URLs into Low Risk, Medium Risk, or High Risk categories.

## Features
The analyzer checks URLs for six suspicious indicators:

- **HTTP Protocol:** Checks whether the URL uses HTTP instead of HTTPS.
- **IP Address:** Detects URLs that use an IP address instead of a domain name.
- **Suspicious Keywords:** Identifies keywords such as login, secure, account, update, and verify.
- **Special Characters:** Checks for potentially suspicious characters.
- **URL Length:** Detects unusually long URLs (more than 80 characters).
- **Subdomains:** Identifies URLs containing too many subdomains.

## Risk Scoring System

| Indicator | Points |
|---|---:|
| HTTP instead of HTTPS | 1 |
| IP address | 2 |
| Suspicious keywords | 1 |
| Special characters | 2 |
| URL length over 80 characters | 1 |
| Too many subdomains | 1 |
| **Maximum Score** | **8** |

## Risk Classification

| Score | Risk Level |
|---|---|
| 0–1 | 🟢 Low Risk |
| 2–4 | 🟡 Medium Risk |
| 5–8 | 🔴 High Risk |

## Technologies Used
- Python 3
- Regular Expressions (`re`)
- IP Address Validation (`ipaddress`)
- URL Parsing (`urllib.parse`)

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Run the Python file.
5. Enter the URL you want to analyze.

## Example

**Input:**
`https://www.linkedin.com/in/samridhi-315289330/`

**Possible Output:**
- Suspicious keyword detected: verify
- Suspicious keyword detected: account
- Risk Score: 1 out of 8
- Risk Level: Low Risk

## Disclaimer

This project uses basic heuristic based detection. It is intended for educational purposes and does not guarantee that a URL is safe or malicious. A low risk result does not mean a website is trustworthy.

## Author
Samridhi created as a beginner friendly Python cybersecurity project to explore URL analysis and basic phishing detection.
