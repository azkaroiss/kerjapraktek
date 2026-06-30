# IMPORTS LIBRARY
import json
from datetime import datetime

import openpyxl
from openpyxl.utils import get_column_letter

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q, CharField, TextField
from django.db.models.functions import TruncMonth
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.utils.timezone import is_aware
from django.views.decorators.cache import never_cache

from .models import ProjectData

# TABLE VIEW
def table_view(request):
    search = request.GET.get("search", "").strip()

    data_list = ProjectData.objects.all().order_by("id")

    if search:
        query = Q()

        for field in ProjectData._meta.fields:
            if isinstance(field, (CharField, TextField)):
                query |= Q(**{f"{field.name}__icontains": search})

        data_list = data_list.filter(query)

    per_page = request.GET.get("per_page", 10)

    try:
        per_page = int(per_page)
        if per_page <= 0:
            per_page = 10
    except:
        per_page = 10

    paginator = Paginator(data_list, per_page)

    page_number = request.GET.get("page")
    data = paginator.get_page(page_number)

    fields = [field for field in ProjectData._meta.fields if field.name != 'id']
    per_page_options = [10, 25, 50, 100]

    return render(request, 'table.html', {
        'data': data,
        'fields': fields,
        'per_page': per_page,
        'per_page_options': per_page_options,
        'search': search,
    })

# AUTHENTICATION
@never_cache
def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(
            request,
            'login.html',
            {'error': 'Username atau password salah'}
        )

    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# CRUD DATA
@login_required
def add_data(request):
    fields = ProjectData._meta.fields

    if request.method == 'POST':

        obj = ProjectData()

        for field in fields:
            if field.name == 'id':
                continue

            value = request.POST.get(field.name)

            if value == "":
                value = None

            setattr(obj, field.name, value)

        obj.save()
        return redirect('table')

    return render(request, 'add.html', {
        'fields': fields
    })

@login_required
def edit_data(request, id):
    data = get_object_or_404(ProjectData, id=id)
    fields = ProjectData._meta.fields

    if request.method == 'POST':

        for field in fields:
            if field.name == 'id':
                continue

            value = request.POST.get(field.name)

            if value == "":
                value = None

            setattr(data, field.name, value)

        data.save()

        page     = request.POST.get('page', 1)
        per_page = request.POST.get('per_page', 10)
        search   = request.POST.get('search', '')

        return redirect(f"{reverse('table')}?page={page}&per_page={per_page}&search={search}")

    return render(request, 'edit.html', {
        'data'    : data,
        'fields'  : fields,
        'page'    : request.GET.get('page', 1),
        'per_page': request.GET.get('per_page', 10),
        'search'  : request.GET.get('search', ''),
    })

@login_required
def delete_data(request, id):
    data = get_object_or_404(ProjectData, id=id)

    if request.method == 'POST':
        data.delete()

    return redirect('table')

# EXPORT EXCEL
def export_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Database Project"

    fields = [
        field for field in ProjectData._meta.fields
        if field.name != 'id'
    ]

    ws.append([field.verbose_name for field in fields])

    for row in ProjectData.objects.all():
        row_data = []

        for field in fields:
            value = getattr(row, field.name)

            if value and hasattr(value, 'tzinfo'):
                if is_aware(value):
                    value = value.replace(tzinfo=None)

            row_data.append(value if value is not None else '')

        ws.append(row_data)

    # Mengatur lebar kolom dan format tanggal
    for col_idx, field in enumerate(fields, start=1):
        col_letter = get_column_letter(col_idx)

        ws.column_dimensions[col_letter].width = 18

        for cell in ws[col_letter]:
            if isinstance(cell.value, (datetime,)):
                cell.number_format = 'yyyy-mm-dd hh:mm:ss'
            elif hasattr(cell.value, 'year'):
                cell.number_format = 'yyyy-mm-dd'

    # Mengirim file ke browser
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    filename = f"DataTable_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.xlsx"
    response['Content-Disposition'] = f'attachment; filename={filename}'

    wb.save(response)
    return response

# FUNGSI PENDUKUNG DASHBOARD
def _chart_by_month(queryset, date_field):
    chart = (
        queryset
        .exclude(**{f"{date_field}__isnull": True})
        .annotate(month=TruncMonth(date_field))
        .values("month")
        .annotate(total=Count("id"))
        .order_by("month")
    )
    labels = [x["month"].strftime("%Y-%m") if x["month"] else "Unknown" for x in chart]
    totals = [x["total"] for x in chart]
    if not labels:
        labels = ["No Data"]
        totals = [0]
    return labels, totals


def _build_activity_timeline(queryset, limit=15):
    activities = []

    event_configs = [
        ("do_release", "DO Release", "fa-circle", "#7c3aed"),
        ("start_install", "Start Install", "fa-circle", "#d97706"),
        ("site_on_air", "Site On Air", "fa-circle", "#16a34a"),
        ("actual_inbound", "Material Inbound", "fa-circle", "#0ea5e9"),
        ("aor_done_date", "AOR Done", "fa-circle", "#ec4899"),
        ("atp_ran_iepms_done_date", "ATP RAN - IEPMS Done", "fa-circle", "#2563eb"),
    ]

    for date_field, label, icon, color in event_configs:
        for item in queryset.exclude(**{f"{date_field}__isnull": True}).order_by(f"-{date_field}")[:8]:
            activities.append({
                "date": getattr(item, date_field),
                "label": label,
                "site": f"{item.new_xl_id} - {item.site_name}" if item.site_name else item.new_xl_id,
                "icon": icon,
                "color": color,
            })

    activities.sort(key=lambda x: x["date"], reverse=True)
    return activities[:limit]

# DASHBOARD
def dashboard_home(request):

    queryset = ProjectData.objects.all()
    total_site = queryset.count()
    total_city = queryset.values("city").distinct().count()
    total_on_progress = queryset.exclude(
        site_on_air__isnull=True
    ).count()

    total_completed = queryset.exclude(
        atp_ran_iepms_done_date__isnull=True
    ).count()
    total_base = total_site or 1

    atp_labels, atp_totals = _chart_by_month(queryset, "atp_ran_iepms_done_date")
    onair_labels, onair_totals = _chart_by_month(queryset, "site_on_air")

    milestone_fields = [
        ("DO Release", "do_release", "#7c3aed"),
        ("Start Install", "start_install", "#d97706"),
        ("Site On Air", "site_on_air", "#16a34a"),
        ("Material Inbound", "actual_inbound", "#0ea5e9"),
        ("AOR Done", "aor_done_date", "#ec4899"),
        ("ATP RAN - IEPMS Done", "atp_ran_iepms_done_date", "#2563eb"),
    ]

    progress_overview = []
    for label, field, color in milestone_fields:
        count = queryset.exclude(**{f"{field}__isnull": True}).count()
        progress_overview.append({
            "label": label,
            "count": count,
            "pct": round(count / total_base * 100, 1),
            "color": color,
        })

    activity_timeline = _build_activity_timeline(queryset)

    context = {
        "atp_chart_json": json.dumps({"labels": atp_labels, "totals": atp_totals}),
        "onair_chart_json": json.dumps({"labels": onair_labels, "totals": onair_totals}),
        "progress_overview": progress_overview,
        "activity_timeline": activity_timeline,
        "total_site": total_site,
        "total_city": total_city,
        "total_on_progress": total_on_progress,
        "total_completed": total_completed,
    }

    return render(request, "dashboard.html", context)

    