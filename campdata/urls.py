from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, HousingViewSet, FamilyViewSet, IndividualViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'housing', HousingViewSet)
router.register(r'families', FamilyViewSet)
router.register(r'individuals', IndividualViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
