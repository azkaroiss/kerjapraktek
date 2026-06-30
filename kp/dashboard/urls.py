from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    path('', lambda request: redirect('login')),
    path('dashboard/', views.dashboard_home, name='dashboard'),   
    path('table/', views.table_view, name='table'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_data, name='add_data'),
    path('edit/<int:id>/', views.edit_data, name='edit_data'),
    path('delete/<int:id>/', views.delete_data, name='delete_data'),
    path('export-excel/', views.export_excel, name='export_excel'),
]
