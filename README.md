# Vulnerability Scanner

A lightweight, extensible Python web vulnerability scanner used for learning and safe testing. Intended for educational use, labs, and inclusion in academic CVs.

## Features
- HTTP header checks (HSTS, CSP, X-Frame-Options, X-Content-Type-Options)
- TLS/HTTPS detection
- Simple plugin-friendly design for more checks
- Generates human-friendly Markdown reports
- Dockerized for easy deployment

## Quick start
1. Create virtualenv: `python -m venv .venv && .\.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Linux/Mac)
2. Install: `pip install -r requirements.txt`
3. Run: `python simple_scanner.py http://testphp.vulnweb.com`
4. Generate report: `python simple_scanner.py --output report.md http://testphp.vulnweb.com`

## What to include on your CV
- Project: Vulnerability Scanner (Python)
- Skills: Networking, HTTP, Web security headers, Docker, CI, unit testing
- Link: GitHub repo (include a short project description and a screenshot of a sample report)

## License
MIT — see LICENSE file.
