
# ShopSecure — E-commerce Web Skimming

## Project Overview

This project demonstrates the security risks of unauthorized
JavaScript execution on e-commerce checkout pages and how
Content Security Policy (CSP) can prevent it.

The application runs locally using Python Flask and uses
synthetic payment information for educational purposes.

## Course Information

- University: AASTMT
- Course: Web Security (CCY4104)
- Lecturer: Dr. Emad Ramadan

## Team Members

| Name | Student ID 
|---|---|
| Mariam Nabil | 231012967 
| Nourhan Mohammed | 231002713 
| Yassine Hesham | 231002215

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Content Security Policy (CSP)

## Installation

1. Install Python.
2. Open the project folder in a terminal.
3. Install the required dependencies:

    python -m pip install -r requirements.txt

4. Start the application:

    python app.py

## Demonstration

### Vulnerable Version

http://127.0.0.1:5000/vulnerable

Open browser Developer Tools and select Console.

The unauthorized demonstration script executes and
displays a fixed synthetic payment reference.

### Protected Version

http://127.0.0.1:5000/secure

Open browser Developer Tools and select Console.

The browser blocks the unauthorized script using
nonce-based Content Security Policy.

The legitimate checkout button continues to work.

## Project Structure

    Web-Skimming-Project/
    ├── app.py
    ├── templates/
    │   └── checkout.html
    ├── static/
    │   ├── style.css
    │   ├── checkout.js
    │   └── skimmer-demo.js
    ├── screenshots/
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Results

- Unauthorized script execution demonstrated.
- Nonce-based CSP successfully implemented.
- Unauthorized script successfully blocked.
- Legitimate checkout functionality preserved.

## Scope and Limitations

This project is a controlled educational simulation.
It uses fixed synthetic data and does not capture,
store, or transmit actual payment information.

The application runs exclusively on localhost.

## Disclaimer

This project was developed for educational purposes
as part of the CCY4104 Web Security course.
