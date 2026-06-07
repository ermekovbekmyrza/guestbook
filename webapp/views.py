from django.shortcuts import render
from .models import Entry

def entry_list(request):
    entries = Entry.objects.filter(status='active').order_by('-created_at')
    return render(request, 'entry_list.html', {'entries': entries})
