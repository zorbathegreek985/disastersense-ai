from twilio.rest import Client

ACCOUNT_SID = "YOUR_ACCOUNT_SID"
AUTH_TOKEN = "YOUR_AUTH_TOKEN"
TWILIO_NUMBER = "YOUR_TWILIO_PHONE"

client = Client(
    ACCOUNT_SID,
    AUTH_TOKEN
)

def send_sms_alert(
    phone_number,
    message
):
    client.messages.create(
        body=message,
        from_=TWILIO_NUMBER,
        to=phone_number
    )