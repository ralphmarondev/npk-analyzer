from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import NpkReading, Plot
from .serializers import NpkReadingSerializer, PlotSerializer

class PlotListCreateView(APIView):
	def get(self, request):
		plots = Plot.objects.filter(is_deleted=False)
		serializer = PlotSerializer(plots, many=True)
		return Response(serializer.data)

	def post(self, request):
		serializer = PlotSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data, status=status.HTTP_201_CREATED)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PlotDetailView(APIView):
	def get_object(self, pk):
		try:
			return Plot.objects.get(pk=pk, is_deleted=False)
		except Plot.DoesNotExist:
			return None

	def get(self, request, pk):
		plot = self.get_object(pk)
		if plot is None:
			return Response({'message': 'Plot not found.'}, status=status.HTTP_404_NOT_FOUND)
		serializer = PlotSerializer(plot)
		return Response(serializer.data)

	def put(self, request, pk):
		plot = self.get_object(pk)
		if plot is None:
			return Response({'message': 'Plot not found.'}, status=status.HTTP_404_NOT_FOUND)
		serializer = PlotSerializer(plot, data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	def delete(self, request, pk):
		plot = self.get_object(pk)
		if plot is None:
			return Response({'message': 'Plot not found.'}, status=status.HTTP_404_NOT_FOUND)
		plot.is_deleted = True
		plot.save(update_fields=['is_deleted', 'updated_at'])
		NpkReading.objects.filter(plot=plot, is_deleted=False).update(is_deleted=True)
		return Response(status=status.HTTP_204_NO_CONTENT)

class NpkReadingListCreateView(APIView):
	def get(self, request):
		readings = NpkReading.objects.filter(is_deleted=False)
		serializer = NpkReadingSerializer(readings, many=True)
		return Response(serializer.data)

	def post(self, request):
		plot_id = request.data.get('plot')
		pin = request.data.get('pin')

		try:
			plot = Plot.objects.get(pk=plot_id, is_deleted=False)
		except Plot.DoesNotExist:
			return Response(
				{'plot': ['Plot not found.']},
				status=status.HTTP_400_BAD_REQUEST,
			)

		if str(plot.pin) != str(pin):
			return Response(
				{'pin': ['Invalid PIN for this plot.']},
				status=status.HTTP_400_BAD_REQUEST,
			)

		serializer = NpkReadingSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data, status=status.HTTP_201_CREATED)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class NpkReadingDetailView(APIView):
	def get_object(self, pk):
		try:
			return NpkReading.objects.get(pk=pk, is_deleted=False)
		except NpkReading.DoesNotExist:
			return None

	def get(self, request, pk):
		reading = self.get_object(pk)
		if reading is None:
			return Response({'message': 'NPK reading not found.'}, status=status.HTTP_404_NOT_FOUND)
		serializer = NpkReadingSerializer(reading)
		return Response(serializer.data)

	def put(self, request, pk):
		reading = self.get_object(pk)
		if reading is None:
			return Response({'message': 'NPK reading not found.'}, status=status.HTTP_404_NOT_FOUND)
		serializer = NpkReadingSerializer(reading, data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	def delete(self, request, pk):
		reading = self.get_object(pk)
		if reading is None:
			return Response({'message': 'NPK reading not found.'}, status=status.HTTP_404_NOT_FOUND)
		reading.is_deleted = True
		reading.save(update_fields=['is_deleted', 'updated_at'])
		return Response(status=status.HTTP_204_NO_CONTENT)