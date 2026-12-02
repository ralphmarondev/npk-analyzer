from django.urls import path

from .views import RoleDetailView, RoleListCreateView

urlpatterns = [
	path('roles/', RoleListCreateView.as_view()),
	path('roles/<int:pk>/', RoleDetailView.as_view())
]