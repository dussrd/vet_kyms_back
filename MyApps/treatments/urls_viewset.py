from rest_framework.routers import DefaultRouter
from .views_viewset import (
    VaccineViewSet,
    VaccineApplicationViewSet,
    MedicationViewSet,
    PrescriptionViewSet,
    PrescriptionMedicationViewSet,
)

router = DefaultRouter()
router.register(r'vaccines', VaccineViewSet)
router.register(r'vaccine-applications', VaccineApplicationViewSet)
router.register(r'medications', MedicationViewSet)
router.register(r'prescriptions', PrescriptionViewSet)
router.register(r'prescription-medications', PrescriptionMedicationViewSet)

urlpatterns = router.urls
