from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import BookingForm
from .models import Menu, Booking
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime

# Import additions for REST API support
from rest_framework import generics, viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .serializers import MenuSerializer, BookingSerializer

# --- Your Original App Views ---
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Booking confirmed successfully!')
            return redirect('book')
        else:
            messages.error(request, 'Please correct the errors below.')
    context = {'form': form}
    return render(request, 'book.html', context)

def menu(request):
    menu_data = Menu.objects.all()
    return render(request, 'menu.html', {'menu': menu_data})

def reservations(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'reservations.html', {'bookings': bookings})

def bookings_json(request):
    try:
        bookings = Booking.objects.all()
        bookings_data = []
        for booking in bookings:
            booking_dict = {
                'model': 'restaurant.booking',
                'pk': booking.id,
                'fields': {
                    'first_name': booking.first_name,
                    'reservation_date': booking.date.strftime('%Y-%m-%d'),
                    'reservation_slot': str(booking.time),
                }
            }
            bookings_data.append(booking_dict)
        return JsonResponse(bookings_data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def bookings_by_date_json(request, date):
    try:
        booking_date = datetime.strptime(date, '%Y-%m-%d').date()
        bookings = Booking.objects.filter(date=booking_date)
        bookings_data = []
        for booking in bookings:
            booking_dict = {
                'model': 'restaurant.booking',
                'pk': booking.id,
                'fields': {
                    'first_name': booking.first_name,
                    'reservation_date': booking.date.strftime('%Y-%m-%d'),
                    'reservation_slot': str(booking.time),
                }
            }
            bookings_data.append(booking_dict)
        return JsonResponse(bookings_data, safe=False)
    except ValueError:
        return JsonResponse({'error': 'Invalid date format. Use YYYY-MM-DD'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def reservations_by_date(request):
    selected_date = request.GET.get('date')
    bookings = Booking.objects.all()
    if selected_date:
        try:
            filter_date = datetime.strptime(selected_date, '%Y-%m-%d').date()
            bookings = bookings.filter(date=filter_date)
        except ValueError:
            messages.error(request, 'Invalid date format.')
    bookings = bookings.order_by('-created_at')
    return render(request, 'reservations.html', {'bookings': bookings, 'selected_date': selected_date})


# --- New Graded REST API Views ---

@api_view(['POST'])
def register(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': 'Username and password required'}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    return Response({'message': 'User created successfully', 'username': user.username}, status=status.HTTP_201_CREATED)

class MenuItemsView(generics.ListCreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]