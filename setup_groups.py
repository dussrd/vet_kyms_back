import os
import django

# Cambia esto si tu proyecto se llama distinto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vet_kyms.settings')
django.setup()

from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from django.db.models import Q

from MyApps.core.models import Pet, Veterinarian, Owner, MedicalRecord
from MyApps.billing.models import Payment
from MyApps.treatments.models import (
    Vaccine,
    VaccineApplication,
    Prescription,
    Medication,
    PrescriptionMedication,
)
from MyApps.clinical.models import Appointment, Procedure, Laboratory


def create_groups_and_permissions():
    print("🔧 Configurando grupos y permisos...")

    # ==================== CREAR GRUPOS ====================
    admin_group, created = Group.objects.get_or_create(name='Administradores')
    if created:
        print("✓ Grupo 'Administradores' creado")

    manager_group, created = Group.objects.get_or_create(name='Gerentes')
    if created:
        print("✓ Grupo 'Gerentes' creado")

    employee_group, created = Group.objects.get_or_create(name='Empleados')
    if created:
        print("✓ Grupo 'Empleados' creado")

    client_group, created = Group.objects.get_or_create(name='Clientes')
    if created:
        print("✓ Grupo 'Clientes' creado")

    # ==================== OBTENER CONTENT TYPES ====================
    ct_owner = ContentType.objects.get_for_model(Owner)
    ct_pet = ContentType.objects.get_for_model(Pet)
    ct_vet = ContentType.objects.get_for_model(Veterinarian)
    ct_medrec = ContentType.objects.get_for_model(MedicalRecord)

    ct_payment = ContentType.objects.get_for_model(Payment)

    ct_vaccine = ContentType.objects.get_for_model(Vaccine)
    ct_vapp = ContentType.objects.get_for_model(VaccineApplication)
    ct_presc = ContentType.objects.get_for_model(Prescription)
    ct_med = ContentType.objects.get_for_model(Medication)
    ct_presc_med = ContentType.objects.get_for_model(PrescriptionMedication)

    ct_app = ContentType.objects.get_for_model(Appointment)
    ct_proc = ContentType.objects.get_for_model(Procedure)
    ct_lab = ContentType.objects.get_for_model(Laboratory)

    all_cts = [
        ct_owner,
        ct_pet,
        ct_vet,
        ct_medrec,
        ct_payment,
        ct_vaccine,
        ct_vapp,
        ct_presc,
        ct_med,
        ct_presc_med,
        ct_app,
        ct_proc,
        ct_lab,
    ]

    print("\n📋 Configurando permisos por grupo...")

    # ==================== ADMINISTRADORES: TODOS LOS PERMISOS ====================
    admin_permissions = Permission.objects.filter(content_type__in=all_cts)
    admin_group.permissions.set(admin_permissions)
    print(f"✓ Administradores: {admin_permissions.count()} permisos (CRUD completo)")

    # ==================== GERENTES: CRUD EXCEPTO ELIMINAR ====================
    manager_permissions = Permission.objects.filter(
        content_type__in=all_cts
    ).exclude(codename__startswith='delete_')
    manager_group.permissions.set(manager_permissions)
    print(f"✓ Gerentes: {manager_permissions.count()} permisos (CRU sin Delete)")

    # ==================== EMPLEADOS: PERMISOS PARA TRABAJAR EN CLÍNICA ====================
    # Pueden ver dueños y veterinarios, pero no tocarlos directamente
    employee_cts_full = [
        ct_pet,
        ct_medrec,
        ct_app,
        ct_proc,
        ct_lab,
        ct_vaccine,
        ct_vapp,
        ct_med,
        ct_presc,
        ct_presc_med,
        ct_payment,
    ]

    employee_permissions = Permission.objects.filter(
        content_type__in=employee_cts_full
    ).exclude(codename__startswith='delete_')

    # Solo ver Owners y Veterinarians
    employee_permissions = list(employee_permissions) + list(
        Permission.objects.filter(
            content_type__in=[ct_owner, ct_vet],
            codename__startswith='view_',
        )
    )

    employee_group.permissions.set(employee_permissions)
    print(f"✓ Empleados: {len(employee_permissions)} permisos (clínica + pagos, sin borrado)")

    # ==================== CLIENTES: SOLO CONSULTAS ====================
    # Pensados para usuarios tipo "dueño" que ven su info desde el front.
    client_cts_view_only = [
        ct_owner,
        ct_pet,
        ct_app,
        ct_presc,
        ct_payment,
        ct_vaccine,
        ct_med,
    ]

    client_permissions = Permission.objects.filter(
        content_type__in=client_cts_view_only,
        codename__startswith='view_',
    )

    client_group.permissions.set(client_permissions)
    print(f"✓ Clientes: {client_permissions.count()} permisos (solo lectura)")

    print("\n🎉 ¡Configuración de permisos completada!")

    # ==================== MOSTRAR RESUMEN ====================
    print("\n📊 RESUMEN DE PERMISOS POR GRUPO:")
    print("=" * 50)

    groups_info = [
        ('Administradores', admin_group, '🔴 CRUD completo en todos los modelos'),
        ('Gerentes', manager_group, '🟠 CRU (sin Delete) en todos los modelos'),
        ('Empleados', employee_group, '🟡 Clínica y pagos (sin Delete)'),
        ('Clientes', client_group, '🟢 Solo consulta de datos relevantes'),
    ]

    for group_name, group_obj, description in groups_info:
        perms = group_obj.permissions.all()
        print(f"\n{group_name}:")
        print(f"  {description}")
        print(f"  Total permisos: {perms.count()}")

        # Agrupar permisos por modelo
        perm_by_model = {}
        for perm in perms:
            model_name = perm.content_type.model
            if model_name not in perm_by_model:
                perm_by_model[model_name] = []
            action = perm.codename.split('_')[0]
            perm_by_model[model_name].append(action)

        for model, actions in perm_by_model.items():
            print(f"    {model}: {', '.join(sorted(set(actions)))}")


def create_test_users():
    print("\n👥 Creando usuarios de prueba...")

    users_data = [
        ('admin', 'admin@test.com', 'admin123', 'Administradores', True, True),
        ('manager', 'manager@test.com', 'manager123', 'Gerentes', True, False),
        ('employee', 'employee@test.com', 'employee123', 'Empleados', False, False),
        ('client', 'client@test.com', 'client123', 'Clientes', False, False),
    ]

    for username, email, password, group_name, is_staff, is_superuser in users_data:
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username, email, password)
            user.is_staff = is_staff
            user.is_superuser = is_superuser
            user.save()

            group = Group.objects.get(name=group_name)
            user.groups.add(group)

            status = "superuser" if is_superuser else "staff" if is_staff else "user"
            print(f"✓ Usuario '{username}' creado ({group_name} - {status})")
        else:
            print(f"⚠️  Usuario '{username}' ya existe")


if __name__ == '__main__':
    create_groups_and_permissions()
    create_test_users()
    print("\n🚀 ¡Configuración completa! Ya tienes grupos, permisos y usuarios de prueba.")
