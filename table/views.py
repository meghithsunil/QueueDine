from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.db import transaction

from .models import RestaurantTable, QueueEntry

def home(request):
    return render(request, 'table/home.html')


def staff_login(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')

        error = 'Invalid username or password.'

    return render(request, 'table/login.html', {'error': error})


@login_required(login_url='/staff-login/')
def dashboard(request):
    waiting_count = QueueEntry.objects.filter(status='waiting').count()

    available_count = RestaurantTable.objects.filter(
        status='available'
    ).count()

    queue_entries = QueueEntry.objects.filter(
        status__in=['waiting', 'called', 'seated']
    ).order_by('queue_number')
    tables = RestaurantTable.objects.all()

    return render(request, 'table/dashboard.html', {
        'waiting_count': waiting_count,
        'available_count': available_count,
        'queue_entries': queue_entries,
        'tables': tables,
    })


def allocate_tables():
    with transaction.atomic():
        waiting_entries = QueueEntry.objects.filter(
            status='waiting',
            assigned_table__isnull=True
        ).order_by('queue_number')

        available_tables = list(
            RestaurantTable.objects.select_for_update()
            .filter(status='available')
            .order_by('capacity', 'table_number')
        )

        for entry in waiting_entries:
            for table in available_tables:
                if table.capacity >= entry.party_size:
                    entry.assigned_table = table
                    entry.status = 'called'
                    entry.save(
                        update_fields=['assigned_table', 'status']
                    )

                    table.status = 'reserved'
                    table.save(update_fields=['status'])

                    available_tables.remove(table)
                    break


def add_customer(request):
    error = ''

    if request.method == 'POST':
        customer_name = request.POST.get(
            'customer_name', ''
        ).strip()

        party_size = request.POST.get('party_size', '')

        if not customer_name:
            error = 'Please enter the customer name.'

        if not error:
            try:
                party_size = int(party_size)
                if party_size < 1:
                    error = 'Number of people must be at least 1.'
            except (ValueError, TypeError):
                error = 'Please enter a valid number of people.'

        if not error:
            last_entry = QueueEntry.objects.order_by(
                '-queue_number'
            ).first()

            next_number = (
                last_entry.queue_number + 1
                if last_entry else 1
            )

            QueueEntry.objects.create(
                queue_number=next_number,
                customer_name=customer_name,
                party_size=party_size,
                status='waiting'
            )

            allocate_tables()
            return redirect('dashboard')

    return render(request, 'table/add_customer.html', {
        'error': error,
        'today': timezone.localdate()
    })



@login_required(login_url='/staff-login/')
@require_POST
def confirm_seating(request, queue_id):
    with transaction.atomic():
        entry = get_object_or_404(
            QueueEntry.objects.select_for_update(),
            id=queue_id
        )

        if entry.status == 'called' and entry.assigned_table:
            table = RestaurantTable.objects.select_for_update().get(
                id=entry.assigned_table_id
            )

            if table.status == 'reserved':
                table.status = 'occupied'
                table.save(update_fields=['status'])

                entry.status = 'seated'
                entry.save(update_fields=['status'])

    return redirect('dashboard')


@login_required(login_url='/staff-login/')
@require_POST
def complete_dining(request, queue_id):
    released = False

    with transaction.atomic():
        entry = get_object_or_404(
            QueueEntry.objects.select_for_update(),
            id=queue_id
        )

        if entry.status == 'seated' and entry.assigned_table:
            table = RestaurantTable.objects.select_for_update().get(
                id=entry.assigned_table_id
            )

            if table.status == 'occupied':
                table.status = 'available'
                table.save(update_fields=['status'])

                entry.status = 'completed'
                entry.save(update_fields=['status'])

                released = True

    if released:
        allocate_tables()

    return redirect('dashboard')


@login_required(login_url='/staff-login/')
def staff_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('dashboard')



@login_required(login_url='/staff-login/')
@require_POST
def cancel_customer(request, queue_id):
    released = False

    with transaction.atomic():
        entry = get_object_or_404(
            QueueEntry.objects.select_for_update(),
            id=queue_id
        )

        # Allow cancellation only before seating.
        if entry.status in ['waiting', 'called']:

            # Release the reserved table if one was assigned.
            if entry.status == 'called' and entry.assigned_table:
                table = RestaurantTable.objects.select_for_update().get(
                    id=entry.assigned_table_id
                )

                if table.status == 'reserved':
                    table.status = 'available'
                    table.save(update_fields=['status'])
                    released = True

            entry.status = 'cancelled'
            entry.save(update_fields=['status'])

    # Allocate released tables to other waiting customers.
    if released:
        allocate_tables()

    return redirect('dashboard')


