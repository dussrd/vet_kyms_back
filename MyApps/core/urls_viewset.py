from rest_framework.routers import DefaultRouter
from .views_viewset import (
    OwnerViewSet,
    VeterinarianViewSet,
    PetViewSet,
    MedicalRecordViewSet,
)

router = DefaultRouter()
router.register(r'owners', OwnerViewSet)
router.register(r'veterinarians', VeterinarianViewSet)
router.register(r'pets', PetViewSet)
router.register(r'medical-records', MedicalRecordViewSet)

urlpatterns = router.urls
