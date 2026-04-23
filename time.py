import time
import random
import requests


class OTP:
    def __init__(self, code, expiry_seconds=300):
        self.code = code
        self.created_time = time.time()
        self.expiry_seconds = expiry_seconds

    def is_expired(self):
        return (time.time() - self.created_time) > self.expiry_seconds


class OTPM:
    def __init__(self):
        self.otp_storage = {}
        self.attempts = {}
        self.last_sent_time = {}
        self.cooldown = 30

        # 🔑 Replace with your Fast2SMS API key
        self.API_KEY = "JPUwQOm9ASjKu1ygHaNTFq2BfCZ65EYtnXDc3peWk0io4lIv7dkhPHxg28VsQqLGNF5Y6W4yjwrCamTB"

    def generate_otp(self):
        return str(random.randint(100000, 999999))

    # 📩 SEND REAL SMS
    def send_sms(self, phone, otp):
        url = "https://www.fast2sms.com/dev/bulkV2"

        payload = {
            "route": "otp",
            "variables_values": otp,
            "numbers": phone
        }

        headers = {
            "authorization": self.API_KEY
        }

        response = requests.post(url, data=payload, headers=headers)
        return response.json()

    def send_otp(self, phone):
        otp_code = self.generate_otp()

        self.otp_storage[phone] = OTP(otp_code)
        self.attempts[phone] = 0
        self.last_sent_time[phone] = time.time()

        # 📲 Send SMS
        res = self.send_sms(phone, otp_code)
        print("SMS Response:", res)

    def resend_otp(self, phone):
        elapsed = time.time() - self.last_sent_time[phone]

        if elapsed < self.cooldown:
            return f"Wait {int(self.cooldown - elapsed)} sec"

        otp_code = self.generate_otp()
        self.otp_storage[phone] = OTP(otp_code)
        self.attempts[phone] = 0
        self.last_sent_time[phone] = time.time()

        res = self.send_sms(phone, otp_code)
        print("SMS Response:", res)

        return "OTP resent"

    def verify_otp(self, phone, user_otp):
        if phone not in self.otp_storage:
            return "No OTP"

        otp_obj = self.otp_storage[phone]

        if otp_obj.is_expired():
            return "Expired"

        if otp_obj.code == user_otp:
            return "Verified"

        self.attempts[phone] += 1

        if self.attempts[phone] >= 3:
            return "Too many attempts"

        return "Invalid OTP"


# 🔹 MAIN
if __name__ == "__main__":
    manager = OTPM()

    phone = input("Enter phone number: ")
    manager.send_otp(phone)

    while True:
        user_input = input("Enter OTP or type 'resend': ")

        if user_input.lower() == "resend":
            print(manager.resend_otp(phone))
            continue

        result = manager.verify_otp(phone, user_input)
        print(result)

        if result == "Verified":
            break