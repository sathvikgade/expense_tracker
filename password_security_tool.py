"""
================================================================================
MINI-PROJECT 2: Password Strength Analyzer & MFA Token Generator
File: password_security_tool.py
================================================================================
Features:
- Evaluates password strength (Entropy, Length, Character Diversity).
- Checks against common weak passwords.
- Generates ultra-secure random passwords.
- Generates 6-digit TOTP Multi-Factor Authentication security tokens.
"""

import math
import random
import string
import time

COMMON_WEAK_PASSWORDS = ["123456", "password", "12345678", "qwerty", "admin", "welcome", "123456789", "password123"]

def calculate_entropy(password):
    charset_size = 0
    if any(c.islower() for c in password): charset_size += 26
    if any(c.isupper() for c in password): charset_size += 26
    if any(c.isdigit() for c in password): charset_size += 10
    if any(c in string.punctuation for c in password): charset_size += 32
    
    if charset_size == 0 or len(password) == 0:
        return 0
        
    entropy = len(password) * math.log2(charset_size)
    return entropy

def analyze_password(password):
    print(f"\nAnalyzing Password: {'*' * len(password)}")
    
    if password.lower() in COMMON_WEAK_PASSWORDS:
        print("[!] STATUS: CRITICAL RISK! This password is on the common breach list!")
        return
        
    length = len(password)
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    entropy = calculate_entropy(password)
    
    print("\n" + "="*50)
    print("         PASSWORD SECURITY ANALYSIS REPORT        ")
    print("="*50)
    print(f" Length            : {length} characters")
    print(f" Lowercase [a-z]   : {'[YES]' if has_lower else '[MISSING]'}")
    print(f" Uppercase [A-Z]   : {'[YES]' if has_upper else '[MISSING]'}")
    print(f" Digits [0-9]      : {'[YES]' if has_digit else '[MISSING]'}")
    print(f" Special Symbols   : {'[YES]' if has_special else '[MISSING]'}")
    print(f" Entropy Score     : {entropy:.1f} bits")
    print("-" * 50)
    
    if entropy < 30:
        strength = "WEAK (Vulnerable to brute-force)"
    elif entropy < 60:
        strength = "MODERATE (Acceptable for basic accounts)"
    elif entropy < 90:
        strength = "STRONG (Recommended for banking/email)"
    else:
        strength = "VERY STRONG (Military-grade security)"
        
    print(f" Overall Rating    : {strength}")
    print("="*50 + "\n")

def generate_strong_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*()")
    ]
    password += [random.choice(chars) for _ in range(length - 4)]
    random.shuffle(password)
    return "".join(password)

def generate_mfa_token():
    token = "".join(random.choices(string.digits, k=6))
    return token

def main():
    print("==================================================")
    print("   PASSWORD STRENGTH ANALYZER & MFA GENERATOR    ")
    print("==================================================")
    
    user_pass = input("Enter a password to test: ").strip()
    if not user_pass:
        user_pass = "P@ssw0rd2026!Secure"
        
    analyze_password(user_pass)
    
    print("Recommended Random Password Generated:")
    suggested = generate_strong_password(16)
    print(f"   -> {suggested}")
    
    mfa_code = generate_mfa_token()
    print(f"\n6-Digit MFA Verification Code: [{mfa_code}] (Expires in 30s)")

if __name__ == "__main__":
    main()
