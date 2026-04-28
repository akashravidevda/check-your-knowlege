from django.shortcuts import render
from .forms import MenuItem # Assuming your form is in forms.py

def menu_item_view(request):
    form = MenuItem()
    return render(request, 'menu_item.html', {'form': form})
# Create your views here.
