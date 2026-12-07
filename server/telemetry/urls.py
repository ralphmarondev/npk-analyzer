from django.urls import path

from .views import *

urlpatterns = [
	path('plots/', PlotListCreateView.as_view(), name='plot-list-create'),
	path('plots/<int:pk>/', PlotDetailView.as_view(), name='plot-detail'),
	path('readings/', NpkReadingListCreateView.as_view(), name='npk-reading-list-create'),
	path('readings/<int:pk>/', NpkReadingDetailView.as_view(), name='npk-reading-detail'),
]