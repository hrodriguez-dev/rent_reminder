import json

from twilio.rest import Client

# This class is responsible for sending WhatsApp notifications via Twilio.
class WhatsappNotificationManager:
    def __init__(self, account_sid: str, auth_token: str, content_sid: str, twilio_whatsapp_number: str) -> None:
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.content_sid = content_sid
        self.twilio_whatsapp_number = twilio_whatsapp_number

        if not self.account_sid or not self.auth_token or not self.content_sid or not self.twilio_whatsapp_number:
            raise ValueError("Twilio account sid, auth token, content sid and WhatsApp number are required")

        self.client = Client(self.account_sid, self.auth_token)

    # Send a pre-approved WhatsApp template message with variables filled in.
    #
    # WhatsApp requires any business-initiated message (i.e. not a reply within
    # a 24-hour customer-initiated window) to use a pre-approved Content Template.
    # Free-form `body` text is not permitted in this scenario, so content_sid +
    # content_variables is the permanent design here, not a trial-only workaround.
    def send_message(self, whatsapp_number: str, content_variables: dict) -> None:
        if not content_variables or not whatsapp_number:
            raise ValueError("WhatsApp number and content variables are required")

        self.client.messages.create(
               from_=f"whatsapp:+1{self.twilio_whatsapp_number}",
               to=f"whatsapp:+1{whatsapp_number}",
               content_sid=self.content_sid,
               content_variables=json.dumps(content_variables))
