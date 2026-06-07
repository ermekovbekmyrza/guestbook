from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Entry
from .forms import EntryForm

def entry_list(request):
    entries = Entry.objects.filter(status='active').order_by('-created_at')
    add_form = EntryForm()
    return render(request, 'entry_list.html', {'entries': entries})

def entry_add(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            Entry.objects.create(
                author_name=form.cleaned_data['author_name'],
                author_email=form.cleaned_data['author_email'],
                text=form.cleaned_data['text']
            )
            return redirect(reverse('entry_list'))
        entries = Entry.objects.filter(status='active')
        return render(request, 'entry_list.html', {
            'entries': entries,
            'add_form': form
        })
    return redirect(reverse('entry_list'))
