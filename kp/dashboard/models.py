from django.db import models

class ProjectData(models.Model):

    # SITE INFORMATION
    site_type = models.CharField(verbose_name="Site Type", max_length=100, null=True, blank=True)
    new_xl_id = models.CharField(verbose_name="New XL ID", max_length=100, null=True, blank=True)
    site_name = models.CharField(verbose_name="Site Name", max_length=255, null=True, blank=True)
    tp_id = models.CharField(verbose_name="TP ID", max_length=100, null=True, blank=True)
    tp_owner = models.CharField(verbose_name="TP Owner", max_length=100, null=True, blank=True)
    lat = models.CharField(verbose_name="Latitude", max_length=50, null=True, blank=True)
    long = models.CharField(verbose_name="Longitude", max_length=50, null=True, blank=True)
    city = models.CharField(verbose_name="City", max_length=100, null=True, blank=True)

    # DO & Team Information
    team_leader = models.CharField(verbose_name="Team Leader", max_length=100, null=True, blank=True)
    plan_on_air = models.DateField(verbose_name="Plan On Air", null=True, blank=True)
    month_on_air = models.CharField(verbose_name="Month On Air", max_length=50, null=True, blank=True)

    # Implementation Status
    do_release = models.DateField(verbose_name="DO Release", null=True, blank=True)
    mos = models.DateField(verbose_name="MOS", null=True, blank=True)
    start_install = models.DateField(verbose_name="Start Install", null=True, blank=True)
    finish_install = models.DateField(verbose_name="Finish Install", null=True, blank=True)
    site_on_air = models.DateField(verbose_name="Site On Air", null=True, blank=True)
    remarks = models.TextField(verbose_name="Remarks", null=True, blank=True)
    implementation_status = models.CharField(
        verbose_name="Implementation Status", 
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_site_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('01_on_air_done', '01. On Air Done'),
            ('02_impl_done_waiting_oa', '02. Imple Done, Waiting OA'),
            ('03_og_implementation', '03. OG Implementation'),
            ('04_ny_start_impl', '04. NY Start Imple'),
            ('05_do_release_waiting_mos', '05. DO Release, Waiting MOS'),
            ('06_site_ny_ready', '06. Site NY Ready'),
        ]
    )

    # EHS & Pre-Install Status
    ehs_activity = models.CharField(verbose_name="EHS Activity", max_length=100, null=True, blank=True)
    pre_install_activity = models.CharField(verbose_name="Pre-Install Activity", max_length=100, null=True, blank=True)
    ehs_preinstall_iepms_status = models.CharField(
        verbose_name="EHS, Pre-Install IEPMS Status",
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_site_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('01_ehs_preinstall_completed', '01. EHS & Pre-Install Completed'),
            ('02_ehs_ny_done', '02. EHS NY Done'),
            ('03_preinstall_ny_done', '03. Pre-Install NY Done'),
            ('04_ehs_preinstall_ny_done', '04. EHS & Pre-Install NY Done'),
            ('05_site_ny_ready', '05. Site NY Ready'),
        ]
    )

    # Dismantle Status
    dismantle_date = models.DateField(verbose_name="Dismantle Date", null=True, blank=True)
    pickup_material_date = models.DateField(verbose_name="Pickup Material Date", null=True, blank=True)
    ldm_validation_submit = models.DateField(verbose_name="LDM Validation Submit", null=True, blank=True)
    ldm_validation_approved = models.DateField(verbose_name="LDM Validation Approved", null=True, blank=True)
    plan_inbound = models.DateField(verbose_name="Plan Inbound", null=True, blank=True)
    actual_inbound = models.DateField(verbose_name="Actual Inbound", null=True, blank=True)
    atp_doc_dismantle = models.DateField(verbose_name="ATP Doc. Dismantle", null=True, blank=True)
    remarks_dismantle = models.TextField(verbose_name="Remarks Dismantle", null=True, blank=True)
    dismantle_status = models.CharField(
        verbose_name="Dismantle Status", 
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_site_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('00_no_dismantle', '00. No Dismantle'),
            ('01_inbound_completed', '01. Inbound Completed'),
            ('02_og_inbound', '02. OG Inbound'),
            ('03_waiting_plan_inbound', '03. Waiting Plan Inbound'),
            ('04_validation_ldm_done', '04. Validation LDM Done'),
            ('05_ldm_under_validation', '05. LDM Under Validation'),
            ('06_need_email_ldm_validation', '06. Need Email LDM Validation'),
            ('07_need_pickup_material', '07. Need Pickup Material'),
            ('08_impl_done_og_dismantle', '08. Imple. Done, OG Dismantle'),
            ('09_site_og_implementation', '09. Site OG Implementation'),
            ('10_dismantle_ny_ready', '10. Dismantle NY Ready'),
        ]
    )

    # Supporting Document Status
    bft_data = models.DateField(verbose_name="BFT Data", null=True, blank=True)
    bft_submit = models.DateField(verbose_name="BFT Submit", null=True, blank=True)
    enva_doc = models.DateField(verbose_name="Enva Doc.", null=True, blank=True)
    bigcross_doc = models.DateField(verbose_name="Bigcross Doc.", null=True, blank=True)
    supporting_document_status = models.CharField(
        verbose_name="Supporting Document Status", 
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('00_no_doc', '00. No Need Document Support'),
            ('01_after_oa', '01. Doc. After OA Completed'),
            ('02_ny_enva', '02. NY Enva Doc.'),
            ('02_ny_bigcross', '02. NY BigCross Doc'),
            ('02_ny_bft', '02. NY BFT Submit'),
            ('02_ny_bft_bigcross', '02. NY BFT Submit, BigCross Doc'),
            ('02_ny_enva_bigcross', '02. NY ENVA Doc, BigCross Doc'),
        ]
    )

    # AOR Status
    aor_start_date = models.DateField(verbose_name="AOR Start Date", null=True, blank=True)
    aor_done_date = models.DateField(verbose_name="AOR Done Date", null=True, blank=True)
    remarks_document = models.TextField(verbose_name="Remarks Document", null=True, blank=True)
    detail_reject = models.TextField(verbose_name="Detail Reject", null=True, blank=True)
    aor_status = models.CharField(
        verbose_name="AOR Status", 
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_site_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('00_no_aor', '00. No AOR'),
            ('01_aor_completed', '01. AOR Completed'),
            ('02_aor_under_review', '02. AOR Under Review'),
            ('03_aor_need_rectify', '03. AOR Need Rectify'),
            ('04_aor_ny_start', '04. AOR NY Start'),
            ('05_aor_ny_ready', '05. AOR NY Ready'),
        ]
    )

    # ATP Status
    atp_ran_iepms_start_date = models.DateField(verbose_name="ATP RAN - IEPMS Start Date", null=True, blank=True)
    atp_ran_iepms_done_date = models.DateField(verbose_name="ATP RAN - IEPMS Done Date", null=True, blank=True)
    atp_ran_generate_start_date = models.DateField(verbose_name="ATP RAN - Generate Start Date", null=True, blank=True)
    atp_ran_generate_done_date = models.DateField(verbose_name="ATP RAN - Generate Done Date", null=True, blank=True)
    remarks_atp = models.TextField(verbose_name="Remarks ATP", null=True, blank=True)
    atp_ran_document_status = models.CharField(
        verbose_name="ATP RAN - Document Status", 
        max_length=60,
        null=True,
        blank=True,
        choices=[
            ('0a_site_cancel', '0a. Site Cancel'),
            ('0b_takeover', '0b. Takeover'),
            ('01_doc_atp_submitted', '01. Doc. ATP Submitted'),
            ('02_doc_atp_under_review_zte', '02. Doc. ATP Under Review ZTE'),
            ('03_qa_approved_need_submit', '03. QA Approved | Need Submit Doc. ATP'),
            ('04_qa_atp_process', '04. QA - ATP Process'),
            ('05_qa_atp_need_rectify', '05. QA - ATP Need Rectify'),
            ('06_qa_ny_process', '06. QA - ATP NY Process'),
            ('07_all_document_ny_ready', '07. All Document NY Ready'),
            ('08_site_ny_ready', '08. Site NY Ready'),
        ]
    )

    def __str__(self):
        return f"{self.site_name} - {self.new_xl_id}"
