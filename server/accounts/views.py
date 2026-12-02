from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import Account
from accounts.serializers import AccountSerializer

class AccountLoginView(APIView):
	permission_classes = [AllowAny]

	def post(self, request):
		username = request.data.get('username')
		password = request.data.get('password')

		if not username or not password:
			return Response(
				{'message': 'Username and password are required.'},
				status=status.HTTP_400_BAD_REQUEST
			)
		account = authenticate(username=username, password=password)
		if account is None:
			return Response(
				{'message': 'Username or password is invalid'},
				status=status.HTTP_401_UNAUTHORIZED
			)

		refresh = RefreshToken.for_user(account)
		serializer = AccountSerializer(account)
		return Response(
			{
				'message': 'Login successful',
				'account': serializer.data,
				'tokens': {
					'refresh': str(refresh),
					'access': str(refresh.access_token),
				}
			},
			status=status.HTTP_200_OK
		)

class AccountRegisterView(APIView):
	permission_classes = [AllowAny]

	def post(self, request):
		serializer = AccountSerializer(data=request.data)

		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data, status=status.HTTP_201_CREATED)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccountListView(APIView):
	def get(self, request):
		accounts = Account.objects.all()

		serializer = AccountSerializer(accounts, many=True)
		return Response(serializer.data)

class AccountDetailView(APIView):
	def get(self, request, pk):
		try:
			account = Account.objects.get(pk=pk)
		except Account.DoesNotExist:
			return Response({'message': 'Account does not exist'}, status=status.HTTP_404_NOT_FOUND)
		serializer = AccountSerializer(account)
		return Response(serializer.data)

class AccountUpdateView(APIView):
	def put(self, request, pk):
		try:
			account = Account.objects.get(pk=pk)
		except Account.DoesNotExist:
			return Response({'message': 'Account does not exist'}, status=status.HTTP_404_NOT_FOUND)
		serializer = AccountSerializer(account, data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccountDeleteView(APIView):
	def delete(self, request, pk):
		try:
			account = Account.objects.get(pk=pk)
		except Account.DoesNotExist:
			return Response({'message': 'Account does not exist'}, status=status.HTTP_404_NOT_FOUND)
		account.delete()
		return Response(status=status.HTTP_204_NO_CONTENT)