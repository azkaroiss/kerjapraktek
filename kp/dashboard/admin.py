from django.contrib import admin
from .models import ProjectData

@admin.register(ProjectData)
class ProjectDataAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'new_xl_id', 'city', 'plan_on_air', 'aor_status')
    search_fields = ('site_name', 'new_xl_id', 'city')
    list_filter = ('city', 'aor_status', 'supporting_document_status')
