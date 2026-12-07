from rest_framework import serializers

from .models import NpkReading, Plot

class PlotSerializer(serializers.ModelSerializer):
	class Meta:
		model = Plot
		fields = '__all__'
		read_only_fields = ['id', 'created_at', 'updated_at']

class NpkReadingSerializer(serializers.ModelSerializer):
	class Meta:
		model = NpkReading
		fields = '__all__'
		read_only_fields = ['id', 'created_at', 'updated_at']