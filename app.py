

from flask import Flask, render_template, make_response
import secrets

app = Flask(__name__)

app.config["TEMPLATES_AUTO_RELOAD"] = True


# Vulnerable version without CSP
@app.route("/")
@app.route("/vulnerable")
def vulnerable():
    return render_template("checkout.html", nonce="")


# Protected version with CSP
@app.route("/secure")
def secure():

    # Generate a random security nonce
    nonce = secrets.token_urlsafe(32)

    response = make_response(
        render_template("checkout.html", nonce=nonce)
    )

    # Apply Content Security Policy
    response.headers["Content-Security-Policy"] = (
        f"default-src 'self'; "
        f"script-src 'nonce-{nonce}'; "
        f"style-src 'self'; "
        f"object-src 'none'; "
        f"base-uri 'none'; "
        f"form-action 'self';"
    )

    return response


# Run the local application
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=True
    )
