from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Entry
from .forms import EntryForm, DeleteForm

def entry_list(request):
    entries = Entry.objects.filter(status='active').order_by('-created_at')
    add_form = EntryForm()
    return render(request, 'entry_list.html', {
    'entries': entries,
    'add_form': add_form
    })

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

def entry_edit(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            entry.author_name = form.cleaned_data['author_name']
            entry.author_email = form.cleaned_data['author_email']
            entry.text = form.cleaned_data['text']
            entry.save()
            return redirect(reverse('entry_list'))
    else:
        form = EntryForm(initial={
            'author_name': entry.author_name,
            'author_email': entry.author_email,
            'text': entry.text
        })
    return render(request, 'entry_edit.html', {'form': form, 'entry': entry})

def entry_delete(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if request.method == 'POST':
        form = DeleteForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            if email == entry.author_email:
                entry.delete()
                return redirect(reverse('entry_list'))
            else:
                form.add_error('email', 'Неверная почта!')
        return render(request, 'entry_delete.html', {
            'form': form,
            'entry': entry
        })
    else:
        form = DeleteForm()
    return render(request, 'entry_delete.html', {'form': form, 'entry': entry})
