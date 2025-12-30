from .models import Birthday
from .forms import BirthdayForm
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from django.urls import reverse_lazy


class BirthdayMixin:
    # Указываем модель, с которой работает CBV...
    model = Birthday    
    # Указываем namespace:name страницы,
    # куда будет перенаправлен пользователь после создания объекта:
    success_url = reverse_lazy('birthday:list')

class BirthdayFormMixin:
    # Указываем имя формы:
    form_class = BirthdayForm
    # Явным образом указываем шаблон:
    template_name = 'birthday/birthday.html'

# Добавляем миксин первым по списку родительских классов.
class BirthdayCreateView(BirthdayMixin, BirthdayFormMixin, CreateView):
    pass

class BirthdayUpdateView(BirthdayMixin, BirthdayFormMixin, UpdateView):
    pass

class BirthdayDeleteView(BirthdayMixin, DeleteView):
    pass

class BirthdayListView(ListView):
    # Указываем модель, с которой работает CBV...
    model = Birthday
    # ...сортировку, которая будет применена при выводе списка объектов:
    ordering = 'id'
    # ...и даже настройки пагинации:
    paginate_by = 10
