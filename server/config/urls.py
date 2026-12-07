from django.urls import include, path

urlpatterns = [
	path('api/', include('roles.urls')),
	path('api/', include('accounts.urls')),
	path('api/', include('telemetry.urls')),
]