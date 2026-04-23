import time
import random


# 🔹 OTP Class
class OTP:
    def __init__(self, code, expiry_seconds=300):
        self.code = code
        self.created_time = time.time()
        self.expiry_seconds = expiry_seconds

    def is_expired(self):
        return (time.time() - self.created_time) > self.expiry_seconds


# 🔹 OTP Manager
class OTPM:
    def __init__(self):
        self.otp_storage = {}
        self.attempts = {}
        self.resend_count = {}
        self.last_sent_time = {}
        self.cooldown = 30

    def generate_otp(self):
        return str(random.randint(100000, 999999))

    def send_otp(self, phone):
        otp_code = self.generate_otp()
        self.otp_storage[phone] = OTP(otp_code)

        self.attempts[phone] = 0
        self.resend_count[phone] = 0
        self.last_sent_time[phone] = time.time()

        print(f"\n📩 OTP sent to {phone}: {otp_code}")

    # ✅ FIXED INDENTATION
    def resend_otp(self, phone):
        if phone not in self.otp_storage:
            return "❌ Please request OTP first"

        # ⏱ cooldown check
        elapsed = time.time() - self.last_sent_time[phone]
        remaining = int(self.cooldown - elapsed)

        if remaining > 0:
            return f"⏳ You can resend OTP after {remaining} seconds"

        # 🔁 resend limit
        if self.resend_count[phone] >= 3:
            return "❌ Resend limit reached"

        # 🔥 generate new OTP
        otp_code = self.generate_otp()
        self.otp_storage[phone] = OTP(otp_code)

        self.resend_count[phone] += 1
        self.attempts[phone] = 0
        self.last_sent_time[phone] = time.time()

        print(f"\n🔥 NEW OTP: {otp_code}")
        return "✅ OTP resent successfully"

    def verify_otp(self, phone, user_otp):
        if phone not in self.otp_storage:
            return "❌ No OTP Found"

        otp_obj = self.otp_storage[phone]

        if otp_obj.is_expired():
            return "⌛ OTP expired"

        if otp_obj.code == user_otp:
            del self.otp_storage[phone]
            return "✅ OTP verified successfully"

        self.attempts[phone] += 1

        if self.attempts[phone] >= 3:
            return "🚫 Too many wrong attempts. Type 'resend'"

        return f"❌ Invalid OTP. Attempts left: {3 - self.attempts[phone]}"

    # optional countdown display
    def show_timer(self, phone):
        while True:
            elapsed = time.time() - self.last_sent_time[phone]
            remaining = int(self.cooldown - elapsed)

            if remaining <= 0:
                print("\r✅ You can now resend OTP!        ")
                break

            print(f"\r⏳ Resend available in: {remaining} sec", end="")
            time.sleep(1)


# 🔹 MAIN PROGRAM
if __name__ == "__main__":
    manager = OTPM()

    phone = input("📱 Enter phone number: ")
    manager.send_otp(phone)

    while True:
        user_input = input("\nEnter OTP or type 'resend': ")

        if user_input.lower() == "resend":
            print(manager.resend_otp(phone))
            continue

        result = manager.verify_otp(phone, user_input)
        print(result)

        if "Too many wrong attempts" in result:
            print("👉 Now you can type 'resend' after 30 sec")

        if result == "✅ OTP verified successfully":
            break