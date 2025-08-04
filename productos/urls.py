from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductoListView.as_view(), name='producto_list'),
    path('nuevo/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('editar/<int:pk>/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('borrar/<int:pk>/', views.ProductoDeleteView.as_view(), name='producto_delete'),
]
