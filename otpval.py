import random
class OTPM:
    def __init__(self,):
        self.otp_storage={}
        self.attempts={}
    def generate_otp(self):
        return str(random.randint(100000,999999))
    def send_otp(self,phone):
        otp_code=self.generate_otp()
        otp_obj=OTP(otp_code)
        
        