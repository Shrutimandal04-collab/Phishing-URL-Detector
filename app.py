from flask import Flask, render_template, request
import re

app = Flask(__name__)

# Function to detect phishing URL
def check_phishing(url):
    score = 0

    # Suspicious keywords
    suspicious_words = [
        "login", "verify", "update", "bank",
        "free", "secure", "account", "paypal"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1

    # Long URL
    if len(url) > 75:
        score += 1

    # Too many dots
    if url.count('.') > 3:
        score += 1

    # IP address in URL
    ip_pattern = r'http[s]?://(?:[0-9]{1,3}\.){3}[0-9]{1,3}'
    if re.match(ip_pattern, url):
        score += 2

    # No HTTPS
    if not url.startswith("https://"):
        score += 1

    # Final Result
    if score >= 4:
        return "⚠️ Phishing URL Detected!"
    elif score >= 2:
        return "⚡ Suspicious URL"
    else:
        return "✅ Safe URL"

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""

    if request.method == 'POST':
        url = request.form['url']
        result = check_phishing(url)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)