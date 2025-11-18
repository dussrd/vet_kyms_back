from rest_framework.routers import DefaultRouter
from .views_viewset import (
    AppointmentViewSet,
    ProcedureViewSet,
    LaboratoryViewSet,
)

router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet)
router.register(r'procedures', ProcedureViewSet)
router.register(r'laboratories', LaboratoryViewSet)

urlpatterns = router.urls
