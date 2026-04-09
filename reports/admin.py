from django.contrib import admin
from .models import IssueReport

@admin.register(IssueReport)
class IssueReportAdmin(admin.ModelAdmin):
    # Columns shown in the admin list
    list_display   = ('reference', 'category', 'location', 'status', 'submitted_at')
    # Filter sidebar on the right
    list_filter    = ('status', 'category')
    # Search bar at the top
    search_fields  = ('reference', 'location')
    # Allows changing status directly in the list without opening each issue
    list_editable  = ('status',)