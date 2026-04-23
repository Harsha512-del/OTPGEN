import time
import random
class OTP:
    def __init__(self,code,expiry_seconds=300):
        self.code=code
        self.created_time=time.time()
        self.expiry_seconds=expiry_seconds
    def is_expired(self):
        return (time.Time()-self.created_time)>self.self.expiry_seconds
