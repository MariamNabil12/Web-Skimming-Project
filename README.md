
# ShopSecure — E-commerce Web Skimming

## Project Overview

This project demonstrates e-commerce web skimming risks
and their prevention using nonce-based Content Security
Policy (CSP).

The application was developed using Python Flask and
operates entirely within a local educational environment
using synthetic customer and payment information.

## Course Information

- University: AASTMT
- Course: Web Security (CCY4104)
- Lecturer: Dr. Emad Ramadan

## Team Members

| Name | Student ID |
|---|---|
| Mariam Nabil | 231012967 |
| Nourhan Mohammed | 231002713 |
| Yassine Hesham | 231002215 |

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Content Security Policy (CSP)
- Python unittest
- Microsoft Edge Developer Tools

## Installation

Install Python and open the project folder in a terminal.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

## Demonstration

### Vulnerable Version

http://127.0.0.1:5000/vulnerable

This version demonstrates the risks associated with
unauthorized JavaScript execution and simulated exposure
of synthetic customer information.

### Protected Version

http://127.0.0.1:5000/secure

This version implements nonce-based CSP to block
the unauthorized demonstration script while preserving
legitimate checkout functionality.

## Project Structure

```text
Web-Skimming-Project/
├── app.py
├── test_security.py
├── templates/
│   └── checkout.html
├── static/
│   ├── style.css
│   ├── checkout.js
│   └── skimmer-demo.js
├── requirements.txt
├── .gitignore
└── README.md
```

## Automated Security Testing

Run the automated tests using:

```bash
python test_security.py
```

The test suite contains seven tests covering:

- Vulnerable page availability
- Protected page availability
- Absence of CSP in the vulnerable version
- Presence of CSP in the protected version
- Nonce matching
- Nonce uniqueness
- Unauthorized script verification

## Security Results

| Security Test | Before CSP | After CSP |
|---|---|---|
| Unauthorized script execution | Allowed | Blocked |
| Legitimate script execution | Allowed | Allowed |
| Checkout functionality | Working | Working |
| CSP header | Absent | Present |
| Nonce verification | Disabled | Enabled |

## Scope and Limitations

This project is a controlled educational proof of concept.
Only fictional customer and payment information is used.

The application operates exclusively on localhost.
No real personal or financial information is collected.

The implemented CSP protects against the demonstrated
unauthorized script but does not guarantee protection
against all web skimming techniques.

## Disclaimer

This project was developed exclusively for educational
purposes as part of the CCY4104 Web Security course.
