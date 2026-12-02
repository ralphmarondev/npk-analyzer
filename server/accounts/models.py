from django.contrib.auth.models import AbstractUser
from django.db import models

from roles.models import Role

class Account(AbstractUser):
	role = models.ForeignKey(
		Role,
		on_delete=models.PROTECT
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.username