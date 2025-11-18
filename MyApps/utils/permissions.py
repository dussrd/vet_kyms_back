from rest_framework.permissions import BasePermission


# --------------------------------------------
# Solo administradores
# --------------------------------------------
class IsAdminUser(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name='Administradores').exists()
        )


# --------------------------------------------
# Gerentes o Administradores
# --------------------------------------------
class IsManagerOrAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.groups.filter(name__in=['Gerentes', 'Administradores']).exists()


# --------------------------------------------
# Empleados, Gerentes o Administradores
# --------------------------------------------
class IsEmployeeOrAbove(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.groups.filter(name__in=['Empleados', 'Gerentes', 'Administradores']).exists()


# --------------------------------------------
# Basado en permisos del modelo (view/add/change/delete)
# --------------------------------------------
class ModelPermissions(BasePermission):
    """
    Verifica permisos tipo:
    - app.view_model
    - app.add_model
    - app.change_model
    - app.delete_model
    """

    perms_map = {
        'GET': ['%(app_label)s.view_%(model_name)s'],
        'OPTIONS': [],
        'HEAD': [],
        'POST': ['%(app_label)s.add_%(model_name)s'],
        'PUT': ['%(app_label)s.change_%(model_name)s'],
        'PATCH': ['%(app_label)s.change_%(model_name)s'],
        'DELETE': ['%(app_label)s.delete_%(model_name)s'],
    }

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        opts = view.queryset.model._meta
        perms = [p % {'app_label': opts.app_label, 'model_name': opts.model_name} 
                 for p in self.perms_map.get(request.method, [])]

        return all(request.user.has_perm(perm) for perm in perms)
