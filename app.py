from datetime import datetime
import random
import textwrap
import traceback
import gspread
from google.oauth2.service_account import Credentials
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Photographer & Gear Manager", page_icon="📸", layout="centered"
)

PEOPLE = [
    {
        "Name": "Ramprasath Thiruneelakandan",
        "Camera Proficiency": "Intermediate",
        "Vertical": "E&L",
        "Division": "6",
        "Phone": "7806854918",
    },
    {
        "Name": "Ridhi Jain",
        "Camera Proficiency": "Beginner",
        "Vertical": "SM&C",
        "Division": "10",
        "Phone": "8595035305",
    },
    {
        "Name": "Devna Srivastava",
        "Camera Proficiency": "No Experience",
        "Vertical": "EC&S",
        "Division": "2",
        "Phone": "8318991700",
    },
    {
        "Name": "Sheetal Narula",
        "Camera Proficiency": "Beginner",
        "Vertical": "C&P",
        "Division": "1",
        "Phone": "9818947559",
    },
    {
        "Name": "Aditi Wairagade",
        "Camera Proficiency": "No Experience",
        "Vertical": "C&P",
        "Division": "HCM",
        "Phone": "975318118",
    },
    {
        "Name": "Rashi Shah",
        "Camera Proficiency": "No Experience",
        "Vertical": "SM&C",
        "Division": "10",
        "Phone": "8879195050",
    },
    {
        "Name": "Niveditha P",
        "Camera Proficiency": "Beginner",
        "Vertical": "C&P",
        "Division": "6",
        "Phone": "7594875015",
    },
    {
        "Name": "Siddharthan R",
        "Camera Proficiency": "Beginner",
        "Vertical": "C&P",
        "Division": "6",
        "Phone": "9188662354",
    },
    {
        "Name": "Vidita",
        "Camera Proficiency": "Intermediate",
        "Vertical": "C&P",
        "Division": "2",
        "Phone": "7383841417",
    },
    {
        "Name": "Stuti Upadhyaya",
        "Camera Proficiency": "Beginner",
        "Vertical": "EC&S",
        "Division": "4",
        "Phone": "7340223555",
    },
    {
        "Name": "Anika Bhatnagar",
        "Camera Proficiency": "Beginner",
        "Vertical": "SM&C",
        "Division": "4",
        "Phone": "7011745590",
    },
    {
        "Name": "Ashin Singla",
        "Camera Proficiency": "Intermediate",
        "Vertical": "EC&S",
        "Division": "9",
        "Phone": "9877524672",
    },
    {
        "Name": "Parinita Kashyap",
        "Camera Proficiency": "Intermediate",
        "Vertical": "SM&C",
        "Division": "4",
        "Phone": "8822056006",
    },
    {
        "Name": "G Rama Saketh",
        "Camera Proficiency": "Intermediate",
        "Vertical": "E&L",
        "Division": "5",
        "Phone": "9444962973",
    },
    {
        "Name": "Anjana Sharma",
        "Camera Proficiency": "Advanced",
        "Vertical": "SM&C",
        "Division": "7",
        "Phone": "7001444387",
    },
    {
        "Name": "Madhuwant Karthik",
        "Camera Proficiency": "Intermediate",
        "Vertical": "E&L",
        "Division": "6",
        "Phone": "9629085498",
    },
    {
        "Name": "Kundan Nagda",
        "Camera Proficiency": "No Experience",
        "Vertical": "SM&C",
        "Division": "7",
        "Phone": "8103079039",
    },
    {
        "Name": "Ajmal Khan",
        "Camera Proficiency": "Intermediate",
        "Vertical": "E&L",
        "Division": "6",
        "Phone": "7470414146",
    },
    {
        "Name": "Shruti Valia",
        "Camera Proficiency": "No Experience",
        "Vertical": "SM&C",
        "Division": "5",
        "Phone": "8169670186",
    },
    {
        "Name": "Khushi Chauhan",
        "Camera Proficiency": "Intermediate",
        "Vertical": "SM&C",
        "Division": "6",
        "Phone": "8511090309",
    },
    {
        "Name": "Uzma khan",
        "Camera Proficiency": "Intermediate",
        "Vertical": "SM&C",
        "Division": "10",
        "Phone": "9152466288",
    },
    {
        "Name": "Samip Tiwari",
        "Camera Proficiency": "No Experience",
        "Vertical": "E&L",
        "Division": "HCM",
        "Phone": "307548711",
    },
    {
        "Name": "Samhita Andhavaram",
        "Camera Proficiency": "Beginner",
        "Vertical": "SM&C",
        "Division": "6",
        "Phone": "9100524052",
    },
    {
        "Name": "Surbhi Goyal",
        "Camera Proficiency": "No Experience",
        "Vertical": "C&P",
        "Division": "9",
        "Phone": "7988198971",
    },
    {
        "Name": "Kareena Malani",
        "Camera Proficiency": "No Experience",
        "Vertical": "C&P",
        "Division": "10",
        "Phone": "8169456379",
    },
    {
        "Name": "Janhavi Singh",
        "Camera Proficiency": "Intermediate",
        "Vertical": "EC&S",
        "Division": "3",
        "Phone": "8840536680",
    },
    {
        "Name": "Soumya Darshan Kamila",
        "Camera Proficiency": "Intermediate",
        "Vertical": "E&L",
        "Division": "9",
        "Phone": "7205890382",
    },
    {
        "Name": "Tejaswi Uday Wagh",
        "Camera Proficiency": "Beginner",
        "Vertical": "SM&C",
        "Division": "7",
        "Phone": "8104693122",
    },
    {
        "Name": "Lakshya Kishnani",
        "Camera Proficiency": "Beginner",
        "Vertical": "EC&S",
        "Division": "3",
        "Phone": "08299814181",
    },
    {
        "Name": "Vardaan Kumar Vutukuri",
        "Camera Proficiency": "Beginner",
        "Vertical": "EC&S",
        "Division": "8",
        "Phone": "9502922102",
    },
    {
        "Name": "Tanmay Vadnere",
        "Camera Proficiency": "Intermediate",
        "Vertical": "C&P",
        "Division": "7",
        "Phone": "9322695453",
    },
    {
        "Name": "Samyak Pattnaik",
        "Camera Proficiency": "Intermediate",
        "Vertical": "EC&S",
        "Division": "7",
        "Phone": "7854093159",
    },
    {
        "Name": "Aditi Sinha",
        "Camera Proficiency": "Intermediate",
        "Vertical": "EC&S",
        "Division": "9",
        "Phone": "7400071592",
    },
]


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


def select_photographers(data, n):
    beginners, intermediates, others = [], [], []

    for person in data:
        prof = str(person.get("Camera Proficiency", "")).strip().lower()
        if prof in ["no experience", "beginner"]:
            beginners.append(person.copy())
        elif prof == "intermediate":
            intermediates.append(person.copy())
        else:
            others.append(person.copy())

    if not beginners or not intermediates:
        st.error("Dataset must contain at least one Beginner and one Intermediate.")
        return []

    selected = []

    p_beg = random.choice(beginners)
    selected.append(p_beg)
    beginners.remove(p_beg)

    p_int = random.choice(intermediates)
    selected.append(p_int)
    intermediates.remove(p_int)

    pool = beginners + intermediates + others
    if (n - 2) > len(pool):
        st.error(f"Requested count ({n}) exceeds total candidates available.")
        return []

    if n - 2 > 0:
        selected.extend(random.sample(pool, n - 2))

    return selected


def save_to_gsheet(event_name, sheet_name, team):
    try:
        spreadsheet, err = get_gsheet_spreadsheet(sheet_name)
        if err:
            return False, err

        sheet = spreadsheet.sheet1

        if len(sheet.get_all_values()) == 0:
            sheet.append_row(
                [
                    "Timestamp",
                    "Event Name",
                    "Name",
                    "Camera Proficiency",
                    "Vertical",
                    "Division",
                    "Phone",
                ]
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        rows_to_append = [
            [
                timestamp,
                event_name,
                p["Name"],
                p["Camera Proficiency"],
                p["Vertical"],
                p["Division"],
                p["Phone"],
            ]
            for p in team
        ]

        sheet.append_rows(rows_to_append)
        return True, "Team selection successfully saved to Google Sheet!"

    except Exception as e:
        tb = traceback.format_exc()
        return False, f"Detailed Error ({type(e).__name__}): {e}\n\nTraceback:\n{tb}"


def save_gear_to_gsheet(sheet_name, gear_tab_name, gear_used, used_by, event_used):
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
                    "Date & Time",
                    "Gear Used",
                    "Used By",
                    "Event Used At",
                ]
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        gear_sheet.append_row([timestamp, gear_used, used_by, event_used])
        return (
            True,
            f"Logged in '{gear_tab_name}' at {timestamp}!",
        )

    except Exception as e:
        tb = traceback.format_exc()
        return False, f"Detailed Error ({type(e).__name__}): {e}\n\nTraceback:\n{tb}"


st.title("📸 Photographer & Gear Manager")

google_sheet_title = st.text_input(
    "Google Sheet File Name", value="Event Photographer Log"
)

tab1, tab2 = st.tabs(["👥 Photographer Selector", "🎒 Camera Gear Log"])

# --- TAB 1: PHOTOGRAPHER SELECTOR ---
with tab1:
    st.caption("Randomly pick photographers with balanced proficiency levels.")

    with st.form("selector_form"):
        event_name = st.text_input("Event Name", value="Annual Meetup 2026")
        n_count = st.number_input(
            "Number of Photographers to Select",
            min_value=2,
            max_value=len(PEOPLE),
            value=3,
        )

        generate_btn = st.form_submit_button("Generate Team", type="primary")

    if "selected_team" not in st.session_state:
        st.session_state.selected_team = []
    if "event_name_state" not in st.session_state:
        st.session_state.event_name_state = ""

    if generate_btn:
        team = select_photographers(PEOPLE, n_count)
        if team:
            st.session_state.selected_team = team
            st.session_state.event_name_state = event_name

    if st.session_state.selected_team:
        st.subheader(
            f"Selected Team for '{st.session_state.event_name_state}' ({len(st.session_state.selected_team)})"
        )

        df = pd.DataFrame(st.session_state.selected_team)
        st.dataframe(
            df[["Name", "Camera Proficiency", "Vertical", "Division", "Phone"]],
            use_container_width=True,
        )

        if st.button("💾 Save Selection to Google Sheet"):
            with st.spinner("Saving to Google Sheets..."):
                success, msg = save_to_gsheet(
                    st.session_state.event_name_state,
                    google_sheet_title,
                    st.session_state.selected_team,
                )
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

# --- TAB 2: CAMERA GEAR LOG ---
with tab2:
    st.caption("Record gear usage with automatic date and time.")

    with st.form("gear_tracker_form", clear_on_submit=True):
        gear_tab_name = st.text_input(
            "New Worksheet Tab Name", value="Camera Gear Log"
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

        log_gear_btn = st.form_submit_button("📍 Save Gear Log", type="primary")

    if log_gear_btn:
        if not gear_used.strip() or not used_by.strip() or not event_used.strip():
            st.warning("Please fill in all three fields before saving.")
        else:
            with st.spinner("Saving to new sheet tab..."):
                success, msg = save_gear_to_gsheet(
                    google_sheet_title,
                    gear_tab_name.strip() or "Camera Gear Log",
                    gear_used.strip(),
                    used_by.strip(),
                    event_used.strip(),
                )
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
