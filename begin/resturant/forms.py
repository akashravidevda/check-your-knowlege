from django.forms import ModelForm
from .models import Menu_Item

class MenuItem(ModelForm):
    class Meta:
        model = Menu_Item
        fields = "__all__"