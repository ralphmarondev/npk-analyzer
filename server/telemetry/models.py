from django.db import models

from accounts.models import Account

class Plot(models.Model):
	name = models.CharField(max_length=20, null=True, blank=True)
	pin = models.CharField(max_length=20, default='0000')
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	is_deleted = models.BooleanField(default=False)

class NpkReading(models.Model):
	owner = models.ForeignKey(
		Account,
		on_delete=models.PROTECT
	)
	plot = models.ForeignKey(
		Plot,
		on_delete=models.CASCADE
	)
	nitrogen = models.DecimalField(max_digits=8, decimal_places=2)
	phosphorus = models.DecimalField(max_digits=8, decimal_places=2)
	potassium = models.DecimalField(max_digits=8, decimal_places=2)
	moisture = models.DecimalField(max_digits=6, decimal_places=2)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	is_deleted = models.BooleanField(default=False)