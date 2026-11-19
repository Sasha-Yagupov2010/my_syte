from django.contrib import admin
from .models import Requests

# Register your models here.
@admin.register(Requests)
class RequestsAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'phone', 'status', 'date')
    list_filter = ('status', 'date')
    search_fields = ('author_name', 'phone', 'text')
    readonly_fields = ('date',)
    list_editable = ('status',)
    date_hierarchy = 'date'
    ordering = ('-date',)