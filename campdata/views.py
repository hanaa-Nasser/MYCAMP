from rest_framework import viewsets
from .models import User, Housing, Family, Individual
from .serializers import UserSerializer, HousingSerializer, FamilySerializer, IndividualSerializer

class UserViewSet(viewsets.ModelViewSet):
	queryset = User.objects.all()
	serializer_class = UserSerializer

class HousingViewSet(viewsets.ModelViewSet):
	queryset = Housing.objects.all()
	serializer_class = HousingSerializer

class FamilyViewSet(viewsets.ModelViewSet):
	queryset = Family.objects.all()
	serializer_class = FamilySerializer

class IndividualViewSet(viewsets.ModelViewSet):
	queryset = Individual.objects.all()
	serializer_class = IndividualSerializer
