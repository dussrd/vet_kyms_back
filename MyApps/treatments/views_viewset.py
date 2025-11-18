from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import Group, User
from django.utils import timezone

from .models import (
    Vaccine,
    VaccineApplication,
    Medication,
    Prescription,
    PrescriptionMedication,
)
from .serializers import (
    VaccineSerializer,
    VaccineApplicationSerializer,
    MedicationSerializer,
    PrescriptionSerializer,
    PrescriptionMedicationSerializer,
)

class BaseModelViewSet(viewsets.ModelViewSet):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def list(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            user_groups = list(request.user.groups.values_list('name', flat=True))

            if not user_groups:
                return Response(
                    {"error": "Usuario sin grupos asignados"},
                    status=status.HTTP_403_FORBIDDEN,
                )

            if 'Empleados' in user_groups and hasattr(self.queryset.model, 'status'):
                self.queryset = self.queryset.filter(status='active')

        return super().list(request, *args, **kwargs)

    def create(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            user_groups = list(request.user.groups.values_list('name', flat=True))
            if 'Gerentes' in user_groups and 'Administradores' not in user_groups:
                if request.data.get('status') == 'inactive':
                    return Response(
                        {
                            "error": "Los gerentes no pueden crear registros inactivos",
                            "user_groups": user_groups,
                        },
                        status=status.HTTP_403_FORBIDDEN,
                    )
        else:
            user_groups = []

        response = super().create(request, *args, **kwargs)

        if response.status_code == status.HTTP_201_CREATED:
            model_name = self.queryset.model.__name__
            print(
                f"✓ {model_name} creado (id={response.data.get('id')}) por: "
                f"{request.user.username or 'anonymous'} ({', '.join(user_groups)})"
            )

        return response

    def update(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            user_groups = list(request.user.groups.values_list('name', flat=True))
            if 'Gerentes' in user_groups and 'Administradores' not in user_groups:
                if request.data.get('status') == 'inactive':
                    return Response(
                        {
                            "error": "Los gerentes no pueden desactivar registros",
                            "user_groups": user_groups,
                        },
                        status=status.HTTP_403_FORBIDDEN,
                    )
        else:
            user_groups = []

        response = super().update(request, *args, **kwargs)

        if response.status_code == status.HTTP_200_OK:
            model_name = self.queryset.model.__name__
            print(
                f"✓ {model_name} actualizado por: "
                f"{request.user.username or 'anonymous'} ({', '.join(user_groups)})"
            )

        return response

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        obj_str = str(instance)
        if request.user.is_authenticated:
            user_groups = list(request.user.groups.values_list('name', flat=True))
        else:
            user_groups = []
        model_name = self.queryset.model.__name__

        response = super().destroy(request, *args, **kwargs)

        if response.status_code == status.HTTP_204_NO_CONTENT:
            print(
                f"⚠️  {model_name} '{obj_str}' eliminado por: "
                f"{request.user.username or 'anonymous'} ({', '.join(user_groups)})"
            )

        return response

    def get_user_permissions_info(self, user):
        model = self.queryset.model
        app_label = model._meta.app_label
        model_name = model._meta.model_name

        if user.is_authenticated:
            user_groups = list(user.groups.values_list('name', flat=True))
            permissions_info = {
                'can_view': user.has_perm(f'{app_label}.view_{model_name}'),
                'can_add': user.has_perm(f'{app_label}.add_{model_name}'),
                'can_change': user.has_perm(f'{app_label}.change_{model_name}'),
                'can_delete': user.has_perm(f'{app_label}.delete_{model_name}'),
            }
        else:
            user_groups = []
            permissions_info = {
                'can_view': True,
                'can_add': True,
                'can_change': True,
                'can_delete': True,
            }

        return {
            'username': user.username,
            'model': f"{app_label}.{model_name}",
            'groups': user_groups,
            'permissions': permissions_info,
            'is_staff': user.is_staff if user.is_authenticated else False,
            'is_superuser': user.is_superuser if user.is_authenticated else False,
        }

    @action(detail=False, methods=['get'])
    def my_permissions(self, request):
        return Response(self.get_user_permissions_info(request.user))

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def statistics(self, request):
        Model = self.queryset.model
        total = self.queryset.count()

        if hasattr(Model, 'status'):
            active = self.queryset.filter(status='active').count()
            inactive = self.queryset.filter(status='inactive').count()
        else:
            active = None
            inactive = None

        return Response({
            'model': Model.__name__,
            'total_objects': total,
            'active_objects': active,
            'inactive_objects': inactive,
            'generated_by': request.user.username or 'anonymous',
            'timestamp': timezone.now().isoformat(),
        })

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def admin_only_stats(self, request):
        Model = self.queryset.model

        data = {
            'model': Model.__name__,
            'total_users': User.objects.count(),
            'total_objects': self.queryset.count(),
            'generated_by': request.user.username or 'anonymous',
        }

        if hasattr(Model, 'status'):
            data['objects_by_status'] = {
                'active': self.queryset.filter(status='active').count(),
                'inactive': self.queryset.filter(status='inactive').count(),
            }

        data['users_by_group'] = {
            group.name: group.user_set.count()
            for group in Group.objects.all()
        }

        return Response(data)


class VaccineViewSet(BaseModelViewSet):
    queryset = Vaccine.objects.all()
    serializer_class = VaccineSerializer


class VaccineApplicationViewSet(BaseModelViewSet):
    queryset = VaccineApplication.objects.all()
    serializer_class = VaccineApplicationSerializer


class MedicationViewSet(BaseModelViewSet):
    queryset = Medication.objects.all()
    serializer_class = MedicationSerializer


class PrescriptionViewSet(BaseModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer


class PrescriptionMedicationViewSet(BaseModelViewSet):
    queryset = PrescriptionMedication.objects.all()
    serializer_class = PrescriptionMedicationSerializer
