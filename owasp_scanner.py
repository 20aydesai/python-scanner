
import re

def scan_code(code):
    vulnerabilities = []

    if re.search(r"SELECT .* FROM .* WHERE .*=", code, re.IGNORECASE):
        vulnerabilities.append("Possible SQL Injection")

    if "<script>" in code.lower():
        vulnerabilities.append("Possible XSS")

    return vulnerabilities

if __name__ == "__main__":
    sample = input("Paste code to scan: ")
    results = scan_code(sample)

    if results:
        print("Vulnerabilities found:")
        for v in results:
            print("-", v)
    else:
        print("No obvious vulnerabilities detected.")
