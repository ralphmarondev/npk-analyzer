from django.urls import path
from .views import *

urlpatterns = [
	path('login/', AccountLoginView.as_view()),
	path('register/', AccountRegisterView.as_view()),
	path('account/detail/<int:pk>/', AccountDetailView.as_view()),
	path('account/update/<int:pk>/', AccountUpdateView.as_view()),
	path('account/delete/<int:pk>/', AccountDeleteView.as_view())
]