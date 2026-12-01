from datetime import datetime, date
import textwrap
import traceback
import gspread
from google.oauth2.service_account import Credentials
import streamlit as st

st.set_page_config(
    page_title="Camera Gear Log", page_icon="⚙️", layout="centered"
)


def enforce_strict_pem(raw_key: str, file_type: str = "PRIVATE KEY") -> str:
    header = f"-----BEGIN {file_type}-----"
    footer = f"-----END {file_type}-----"
    clean_text = raw_key.strip().strip('"').strip("'")
    clean_text = (
        clean_text.replace("\\n", "").replace("\n", "").replace("\r", "")
    )
    clean_text = clean_text.replace(header, "").replace(footer, "").strip()
    wrapped_lines = textwrap.wrap(clean_text, width=64)
    body = "\n".join(wrapped_lines)
    return f"{header}\n{body}\n{footer}\n"


def get_gsheet_spreadsheet(sheet_name):
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]

    if "gcp_service_account" not in st.secrets:
        return (
            None,
            "Secrets missing: Could not find [gcp_service_account] in Streamlit Secrets.",
        )

    creds_dict = dict(st.secrets["gcp_service_account"])
    creds_dict["private_key"] = enforce_strict_pem(
        creds_dict["private_key"], "PRIVATE KEY"
    )

    creds = Credentials.from_service_account_info(creds_dict, scopes=scopes)
    client = gspread.authorize(creds)

    try:
        spreadsheet = client.open(sheet_name)
        return spreadsheet, None
    except gspread.exceptions.SpreadsheetNotFound:
        client_email = creds_dict.get("client_email", "your service account email")
        return (
            None,
            f"Google Sheet named '{sheet_name}' not found. Please open your sheet and click Share to give Editor access to:\n{client_email}",
        )


def save_gear_to_gsheet(sheet_name, gear_tab_name, usage_date, gear_used, used_by, event_used):
    try:
        spreadsheet, err = get_gsheet_spreadsheet(sheet_name)
        if err:
            return False, err

        try:
            gear_sheet = spreadsheet.worksheet(gear_tab_name)
        except gspread.exceptions.WorksheetNotFound:
            gear_sheet = spreadsheet.add_worksheet(
                title=gear_tab_name, rows="1000", cols="10"
            )

        if len(gear_sheet.get_all_values()) == 0:
            gear_sheet.append_row(
                [
                    "Usage Date",
                    "Gear Used",
                    "Used By",
                    "Event Used At",
                    "Logged At (Timestamp)",
                ]
            )

        logged_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted_date = usage_date.strftime("%Y-%m-%d")

        gear_sheet.append_row(
            [formatted_date, gear_used, used_by, event_used, logged_timestamp]
        )
        return (
            True,
            f"Logged in '{gear_tab_name}' for {formatted_date}!",
        )

    except Exception as e:
        tb = traceback.format_exc()
        return False, f"Detailed Error ({type(e).__name__}): {e}\n\nTraceback:\n{tb}"


st.title("⚙️ Camera Gear Log")
st.caption("Record gear usage with date selection and automatic timestamping.")

google_sheet_title = st.text_input(
    "Google Sheet File Name", value="Gear Log"
)

with st.form("gear_tracker_form", clear_on_submit=True):
    gear_tab_name = st.text_input(
        "Worksheet Tab Name", value="Camera Gear Log"
    )
    usage_date = st.date_input(
        "Date Used", value=date.today()
    )
    gear_used = st.text_input(
        "Which gear was used?",
        placeholder="e.g., Sony A7 III + 50mm Lens, Tripod",
    )
    used_by = st.text_input(
        "Who used it?",
        placeholder="e.g., Anjana Sharma",
    )
    event_used = st.text_input(
        "What event was it used at?",
        placeholder="e.g., Annual Meetup 2026",
    )

    log_gear_btn = st.form_submit_button("⚙️ Save Gear Log", type="primary")

if log_gear_btn:
    if not gear_used.strip() or not used_by.strip() or not event_used.strip():
        st.warning("Please fill in all fields before saving.")
    else:
        with st.spinner("Saving to Google Sheets..."):
            success, msg = save_gear_to_gsheet(
                google_sheet_title.strip(),
                gear_tab_name.strip() or "Camera Gear Log",
                usage_date,
                gear_used.strip(),
                used_by.strip(),
                event_used.strip(),
            )
            if success:
                st.success(msg)
            else:
                st.error(msg)
