from google.oauth2.service_account import Credentials
import gspread

# This class is responsible for talking to the Google Sheet.
class GoogleSheetManager:
    def __init__(self, json_credentials: str) -> None:
        if not json_credentials:
            raise ValueError("Json_credentials file path is required")

        self.json_credentials = json_credentials
        self.scopes = ['https://www.googleapis.com/auth/spreadsheets']
        self.google_credentials = Credentials.from_service_account_file(
            filename=self.json_credentials, scopes=self.scopes)

        self.gspread_client = gspread.authorize(self.google_credentials)


    # Get all the sheet values
    def read_all_values(self, spreadsheet_key: str, worksheet_name: str):
        if not spreadsheet_key or not worksheet_name:
            raise ValueError("Spreadsheet key and worksheet name are required")

        try:
            spreadsheet = self.gspread_client.open_by_key(spreadsheet_key)
        except gspread.exceptions.SpreadsheetNotFound:
            raise ValueError(f"No spreadsheet found for key: {spreadsheet_key}")

        try:
            value_list = spreadsheet.worksheet(worksheet_name).get_all_values()
        except gspread.exceptions.WorksheetNotFound:
            raise ValueError(f"No worksheet named {worksheet_name} in that spreadsheet")

        return value_list