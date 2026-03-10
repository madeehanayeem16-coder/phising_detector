# PHISHING DETECTOR

bad_words = ["verify your account", "account suspended", "you have won", "free gift", "dear customer"]
bad_url_words = ["login", "verify", "secure", "update"]
fake_brands = ["paypal", "amazon", "google", "apple", "microsoft"]

def check_url(url):
    score = 0
    url = url.lower()
    if url.startswith("http://"):
        score += 20
        print("- Not secure (http)")
    if "@" in url:
        score += 30
        print("- Contains @ symbol")
    for word in bad_url_words:
        if word in url:
            score += 10
            print("- Suspicious word: " + word)
            break
    for brand in fake_brands:
        if brand in url and brand + ".com" not in url:
            score += 40
            print("- Fake " + brand + " site!")
            break
    return score

def check_email(subject, body):
    score = 0
    text = subject.lower() + " " + body.lower()
    for word in bad_words:
        if word in text:
            score += 15
            print("- Suspicious phrase: " + word)
    if "urgent" in text or "immediately" in text or "24 hours" in text:
        score += 20
        print("- Creates urgency")
    if "password" in text or "credit card" in text or "bank details" in text:
        score += 25
        print("- Asks for sensitive info")
    return score

def show_result(score):
    if score >= 70:
        print("Score: " + str(score) + "/100 --> HIGH RISK!")
    elif score >= 40:
        print("Score: " + str(score) + "/100 --> MEDIUM RISK")
    else:
        print("Score: " + str(score) + "/100 --> LOW RISK")

print("=== PHISHING DETECTOR ===")
while True:
    print("\n1. Check URL")
    print("2. Check Email")
    print("3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        url = input("Enter URL: ")
        score = check_url(url)
        show_result(score)
    elif choice == "2":
        subject = input("Subject: ")
        body = input("Body: ")
        score = check_email(subject, body)
        show_result(score)
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Enter 1, 2 or 3")
