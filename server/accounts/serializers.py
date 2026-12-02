from rest_framework import serializers

from .models import Account

class AccountSerializer(serializers.ModelSerializer):
	class Meta:
		model = Account
		fields = [
			'id',
			'username',
			'password',
			'first_name',
			'last_name',
			'role',
			'created_at',
			'updated_at'
		]
		extra_kwargs = {
			'password': {
				'write_only': True
			}
		}

	def create(self, validated_data):
		password = validated_data.pop('password')

		account = Account.objects.create(**validated_data)
		account.set_password(password)
		account.save()

		return account

	def update(self, instance, validated_data):
		password = validated_data.pop('password', None)

		for attr, value in validated_data.items():
			setattr(instance, attr, value)

		if password:
			instance.set_password(password)
		instance.save()
		return instance