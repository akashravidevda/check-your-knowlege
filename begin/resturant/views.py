from django.shortcuts import render , HttpResponse
from .forms import MenuItem # Assuming your form is in forms.py
from .models import Menu_Item # Assuming your model is in models.py

def menu_item_view(request):
    items = Menu_Item.objects.all()
    print(items)
    if request.method == 'POST':
        form = MenuItem(request.POST , request.FILES)  # Include request.FILES for file uploads
        if form.is_valid():
            # Process the form data here (e.g., save to database)
            form.save()
            return HttpResponse('success.html')  # Redirect to a success page
        else :
            print(form.errors)
    else:   
        form = MenuItem()
    return render(request, 'menu_item.html', {'form': form , 'items': items})
# Create your views here.
