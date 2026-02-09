from django.urls import reverse_lazy
from django.views.generic import (
    CreateView, ListView, UpdateView, DeleteView, DetailView
)

from .forms import BirthdayForm
from .models import Birthday


class BirthdayListView(ListView):
    model = Birthday
    ordering = 'id'
    paginate_by = 10


class BirthdayMixin:
    model = Birthday
    success_url = reverse_lazy('birthday:list')


class BirthdayCreateView(BirthdayMixin, CreateView):
    form_class = BirthdayForm


class BirthdayUpdateView(BirthdayMixin, UpdateView):
    form_class = BirthdayForm


class BirthdayDeleteView(BirthdayMixin, DeleteView):
    pass


class BirthdayDetailView(BirthdayMixin, DetailView):
    model = Birthday
