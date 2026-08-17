import os
from dotenv import load_dotenv
load_dotenv()
from google_sheet_manager import GoogleSheetManager
from whatsapp_notification_manager import WhatsappNotificationManager

# Twilio setup
ACCOUNT_SID = os.getenv('ACCOUNT_SID')
AUTH_TOKEN = os.getenv('AUTH_TOKEN')
CONTENT_SID = os.getenv('CONTENT_SID')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER')

# Google sheet setup
GOOGLE_CREDENTIALS_PATH = os.getenv('GOOGLE_CREDENTIALS_PATH')
SHEET_ID = os.getenv('SHEET_ID')
SHEET_NAME = os.getenv('SHEET_NAME')

# Talks to Google sheet
google_sheet_manager = GoogleSheetManager(GOOGLE_CREDENTIALS_PATH)

# Send Whatsapp message
whatsapp = WhatsappNotificationManager(account_sid=ACCOUNT_SID,
                                       auth_token=AUTH_TOKEN,
                                       content_sid=CONTENT_SID,
                                       twilio_whatsapp_number=TWILIO_WHATSAPP_NUMBER)

# Get all Tenants information from the google sheet
values_list = google_sheet_manager.read_all_values(SHEET_ID, SHEET_NAME)

# Send notification to the tenants that have unpaid rents.
for value in values_list:
    if value[5] == "Unpaid":
        message = f"Hi {value[0]}, reminder: rent of {value[3]} for unit {value[2]} is due. Thank You!"
        content_variables = {
            "1": value[0],   # tenant name
            "2": value[3],   # amount due
            "3": value[2]   # unit
        }
        
        try:
            whatsapp.send_message(whatsapp_number=value[1], content_variables=content_variables)
            print(message)
        except Exception as error:
            # One bad tenant data shouldn't stop the rest of the run
            print(f"Fail to send reminder to {value[0]} ({value[1]}): {error}")