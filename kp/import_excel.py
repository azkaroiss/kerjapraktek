import os
import django
import pandas as pd

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from dashboard.models import ProjectData

# =========================
# HELPERS (ANTI ERROR)
# =========================
def safe_date(value):
    dt = pd.to_datetime(value, errors="coerce")
    if pd.isna(dt):
        return None
    return dt.date()

def safe_text(value):
    if pd.isna(value):
        return None
    value = str(value).strip()
    if value.lower() in ["nan", "none", ""]:
        return None
    return value


# =========================
# LOAD EXCEL
# =========================
df = pd.read_excel("Data_xlsmart.xlsx")

# ganti NaN → None
df = df.where(pd.notnull(df), None)


# =========================
# DATE COLUMNS CLEANING (optional safety layer)
# =========================
date_columns = [
    "Plan On Air", "DO Release", "MOS",
    "Start Install", "Finish Install", "Site On Air",
    "Dismantle Date",
    "Pickup \nMaterial Date",
    "LDM Validation \nSubmit",
    "LDM Validation \nApproved",
    "Plan \nInbound", "Actual \nInbound",
    "ATP Doc. \nDismantle",
    "BFT Data", "BFT Submit", "ENVA Doc.",
    "AOR Start Date", "AOR Done Date",
    "ATP RAN - IEPMS\nStart Date",
    "ATP RAN - IEPMS\nDone Date",
    "ATP RAN - Generate\nStart Date",
    "ATP RAN - Generate\nDone Date",
]

for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

df = df.where(pd.notnull(df), None)


# =========================
# INSERT DATA
# =========================
for _, row in df.iterrows():
    ProjectData.objects.create(

        # TEXT FIELDS
        site_type=safe_text(row.get("Site Type")),
        new_xl_id=safe_text(row.get("New XL ID")),
        site_name=safe_text(row.get("Site Name")),
        tp_id=safe_text(row.get("TP ID")),
        tp_owner=safe_text(row.get("TP Owner")),
        lat=safe_text(row.get("Lat")),
        long=safe_text(row.get("Long")),
        city=safe_text(row.get("City")),
        team_leader=safe_text(row.get("Team Leader")),
        remarks=safe_text(row.get("Remarks")),

        implementation_status=row.get("1. Implementation \nStatus"),
        ehs_activity=row.get("EHS\nActivity"),
        pre_install_activity=row.get("Pre-Install\nActivity"),
        ehs_preinstall_iepms_status=row.get("2. EHS, Pre-Install IEPMS \nStatus"),

        dismantle_status=row.get("3. Dismantle \nStatus"),
        supporting_document_status=row.get("4. Supporting Document\nStatus"),
        aor_status=row.get("5. AOR Status"),
        atp_ran_document_status=row.get("6. ATP RAN Document Status"),

        remarks_dismantle=safe_text(row.get("Remarks Dismantle")),
        remarks_document=safe_text(row.get("Remarks Document")),
        detail_reject=safe_text(row.get("Detail Reject")),
        remarks_atp=safe_text(row.get("Remarks ATP")),

        # DATE FIELDS (SAFE)
        plan_on_air=safe_date(row.get("Plan On Air")),
        month_on_air=safe_text(row.get("Month On Air")),
        do_release=safe_date(row.get("DO Release")),
        mos=safe_date(row.get("MOS")),
        start_install=safe_date(row.get("Start Install")),
        finish_install=safe_date(row.get("Finish Install")),
        site_on_air=safe_date(row.get("Site On Air")),

        dismantle_date=safe_date(row.get("Dismantle Date")),
        pickup_material_date=safe_date(row.get("Pickup \nMaterial Date")),
        ldm_validation_submit=safe_date(row.get("LDM Validation \nSubmit")),
        ldm_validation_approved=safe_date(row.get("LDM Validation \nApproved")),

        plan_inbound=safe_date(row.get("Plan \nInbound")),
        actual_inbound=safe_date(row.get("Actual \nInbound")),

        atp_doc_dismantle=safe_date(row.get("ATP Doc. \nDismantle")),

        bft_data=safe_date(row.get("BFT Data")),
        bft_submit=safe_date(row.get("BFT Submit")),
        enva_doc=safe_date(row.get("ENVA Doc.")),
        bigcross_doc=safe_date(row.get("BigCross Doc.")),

        aor_start_date=safe_date(row.get("AOR Start Date")),
        aor_done_date=safe_date(row.get("AOR Done Date")),

        atp_ran_iepms_start_date=safe_date(row.get("ATP RAN - IEPMS\nStart Date")),
        atp_ran_iepms_done_date=safe_date(row.get("ATP RAN - IEPMS\nDone Date")),

        atp_ran_generate_start_date=safe_date(row.get("ATP RAN - Generate\nStart Date")),
        atp_ran_generate_done_date=safe_date(row.get("ATP RAN - Generate\nDone Date")),
    )