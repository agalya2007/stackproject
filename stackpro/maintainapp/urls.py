from django.urls import path
from . import views
urlpatterns=[
    path("",views.add_product,name="add_products"),
    path("show/",views.show_products,name="show_products"),
    path("update/<str:id>/",views.update_product,name="update_product"),
    path("delete/<str:id>/",views.delete_product,name="delete_product"),


]