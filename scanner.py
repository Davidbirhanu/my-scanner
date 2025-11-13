import requests
import sys

def check_csp(url):
    try:
        response = requests.get(url, timeout=10)
        if 'Content-Security-Policy' in response.headers:
            return "Present"
        else:
            return "Missing"
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python scanner.py <urls_file>")
        sys.exit(1)

    urls_file = sys.argv[1]

    try:
        with open(urls_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File '{urls_file}' not found.")
        sys.exit(1)

    if not urls:
        print(f"No URLs found in '{urls_file}'.")
        sys.exit(0)

    print(f"{'URL':<50} {'Content-Security-Policy Header':<30}")
    print(f"{'-'*50} {'-'*30}")

    for url in urls:
        status = check_csp(url)
        print(f"{url:<50} {status:<30}")

if __name__ == "__main__":
    main()
