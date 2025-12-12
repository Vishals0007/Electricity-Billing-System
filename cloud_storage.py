import gspread
from oauth2client.service_account import ServiceAccountCredentials

def get_sheet(sheet_name="ElectricityBills"):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name("YOUR_CREDENTIALS_FILE.json", scope)
    client = gspread.authorize(creds)
    try:
        sheet = client.open(sheet_name).sheet1
    except gspread.SpreadsheetNotFound:
        sheet = client.create(sheet_name).sheet1
    return sheet

def append_bill_record(name, address, service, units, bill):
    sheet = get_sheet()
    sheet.append_row([name, address, service, units, bill])