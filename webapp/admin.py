from django.contrib import admin
from .models import Entry

class EntryAdmin(admin.ModelAdmin):
    list_display = ['id', 'author_name', 'author_email', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['author_name', 'author_email']

admin.site.register(Entry, EntryAdmin)
