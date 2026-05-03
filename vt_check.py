import requests

API_KEY = "6166bc246e29eaf7e7c88e0f05b1dcbf09bdec8880e9ddfc5c6061d009fdd3de"

ip = "8.8.8.8"
url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"

headers = {
    "x-apikey": API_KEY
}

response = requests.get(url, headers=headers)
data = response.json()

stats = data["data"]["attributes"]["last_analysis_stats"]

print("\n--- VirusTotal Report ---")
print("IP Address:", ip)
print("Malicious:", stats["malicious"])
print("Suspicious:", stats["suspicious"])
print("Harmless:", stats["harmless"])
print("Undetected:", stats["undetected"])