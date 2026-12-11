import re

SHORTENERS = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly"]

def check_urls(text: str) -> list[str]:
    warnings = []
    urls = re.findall(r"https?://\S+", text)

    for url in urls:
        if any(short in url for short in SHORTENERS):
            warnings.append(f"Shortened URL detected: {url}")
        if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
            warnings.append(f"Raw IP address link: {url}")
        if "@" in url:
            warnings.append(f"Suspicious '@' redirect in URL: {url}")

    return warnings

if __name__ == "__main__":
    sample = input("Paste email text to check links: ")
    alerts = check_urls(sample)
    print("\n".join(alerts) if alerts else "No suspicious links found.")
