"""sample_data.py — small synthetic-but-realistic URL set so the project runs out of the box.
Replace with a real labelled dataset for production results."""
import random
import pandas as pd

random.seed(7)

LEGIT_HOSTS = [
    "google.com", "github.com", "wikipedia.org", "amazon.com", "microsoft.com",
    "stackoverflow.com", "linkedin.com", "apple.com", "paypal.com", "netflix.com",
    "bbc.co.uk", "nytimes.com", "huggingface.co", "python.org", "cloudflare.com",
]
LEGIT_PATHS = ["", "/", "/login", "/account", "/help", "/search?q=ml", "/docs/intro", "/user/profile"]

# phishing patterns: brand look-alikes, hyphen stuffing, odd TLDs, IP hosts, long subdomains
PHISH_TEMPLATES = [
    "http://{brand}-secure-login.{tld}/verify",
    "http://secure.{brand}.account-update.{tld}/signin",
    "http://{brand}.com.{rand}.{tld}/confirm?id={n}",
    "http://{ip}/{brand}/login.php",
    "http://{brand}{n}-support.{tld}/reset-password",
    "https://login-{brand}.{tld}/auth/verify-account",
    "http://{brand}-billing.{rand}.{tld}/update-card",
]
BRANDS = ["paypal", "apple", "amazon", "microsoft", "netflix", "bankofamerica", "facebook", "google"]
BAD_TLDS = ["xyz", "top", "click", "online", "info", "live", "tk"]


def _ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


def load_sample_urls(n_each: int = 220) -> pd.DataFrame:
    rows = []
    for _ in range(n_each):
        host = random.choice(LEGIT_HOSTS)
        path = random.choice(LEGIT_PATHS)
        scheme = random.choice(["https://", "https://", "http://"])
        rows.append((f"{scheme}{host}{path}", 0))
    for _ in range(n_each):
        t = random.choice(PHISH_TEMPLATES)
        url = t.format(brand=random.choice(BRANDS), tld=random.choice(BAD_TLDS),
                       rand="".join(random.choices("abcdef0123456789", k=6)),
                       n=random.randint(10, 9999), ip=_ip())
        rows.append((url, 1))
    df = pd.DataFrame(rows, columns=["url", "label"]).sample(frac=1, random_state=1).reset_index(drop=True)
    return df


if __name__ == "__main__":
    df = load_sample_urls()
    df.to_csv("sample_urls.csv", index=False)
    print(f"Wrote sample_urls.csv ({len(df)} rows)")
