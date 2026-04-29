from django.urls import path 
from . import views

urlpatterns =[
 path("menu-item/", views.menu_item_view, name="menu_item" )
 

]