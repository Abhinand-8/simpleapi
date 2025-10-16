from django.urls import path
from apiapp import views
from .views import productview
urlpatterns = [
    path('product',productview.as_view()),
    path('product/<int:id>',productview.as_view())
    
]