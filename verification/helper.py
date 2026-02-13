from django.conf import settings
from twilio.rest import Client

class MessageHandler:
    phone_number=None
    otp=None
    def __init__(self,phone_number,otp) -> None:
        self.phone_number=phone_number
        self.otp=otp
        
    def send_otp_via_message(self):     
        client= Client(settings.ACCOUNT_SID,settings.AUTH_TOKEN)
        phone_number = self.phone_number.lstrip("0")
        to_number = f"{settings.COUNTRY_CODE}{phone_number}"
        print("TWILIO TO NUMBER:", to_number)
        verification = client.verify.services(settings.TWILIO_VERIFY_SERVICE_SID).verifications.create(to=f"{settings.COUNTRY_CODE}{self.phone_number}",channel="sms")
    def send_otp_via_whatsapp(self):
        client = Client(settings.ACCOUNT_SID, settings.AUTH_TOKEN)

        to_number = f"whatsapp:{settings.COUNTRY_CODE}{self.phone_number.lstrip('0')}"

        print("TWILIO WHATSAPP TO:", repr(to_number))

        message = client.messages.create(
            body=f"Your OTP is: {self.otp}",
            from_=settings.TWILIO_WHATSAPP_NUMBER,   # whatsapp:+14155238886
            to=to_number
        )
