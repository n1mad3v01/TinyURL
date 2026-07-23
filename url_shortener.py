import json
import urllib.parse
import urllib.request
import sys

def shorten_url(long_url: str) -> str:
    """
    Shortens a given URL using the TinyURL API.
    """
    api_url = f"http://tinyurl.com/api-create.php?url={urllib.parse.quote(long_url)}"
    
    try:
        request = urllib.request.Request(
            api_url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(request) as response:
            if response.status == 200:
                return response.read().decode('utf-8')
            else:
                raise Exception(f"Server returned status code: {response.status}")
    except Exception as e:
        return f"Error: Could not shorten URL. ({str(e)})"

def main():
    print("=== Simple Python URL Shortener ===")
    
    # Check if URL was passed as a command-line argument
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        target_url = input("Enter the URL to shorten: ").strip()

    if not target_url:
        print("Error: URL cannot be empty.")
        return

    # Basic URL validation
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url

    print("\nShortening URL...")
    short_url = shorten_url(target_url)
    print(f"Result: {short_url}\n")

if __name__ == "__main__":
    main()
