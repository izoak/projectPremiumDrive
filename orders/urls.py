from django.urls import path
from .views import OrderListCreateView, ReviewListCreateView

urlpatterns = [
    path('orders/', OrderListCreateView.as_view(), name='orders'),
    path('reviews/', ReviewListCreateView.as_view(), name='reviews'),
]