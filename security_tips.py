import random

tips = [
    "Use a different password for every account.",
    "Enable two-factor authentication (2FA) on all important accounts.",
    "Never click links in emails you were not expecting.",
    "Keep your software and operating system updated.",
    "Lock your computer screen when you walk away.",
    "Do not plug in USB drives you find or do not recognize.",
    "Use a password manager instead of writing passwords down.",
    "Be careful what you share on social media — attackers use it against you.",
    "Always verify who you are talking to before sharing sensitive information.",
    "Back up your important files regularly.",
    "Use a VPN when connected to public Wi-Fi.",
    "Report suspicious emails or behavior to your IT or security team.",
]

print("--- Daily Security Tip ---")
print(random.choice(tips))
print("--------------------------")
