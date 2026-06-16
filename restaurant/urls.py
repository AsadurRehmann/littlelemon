from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r'tables', views.BookingViewSet)

urlpatterns = [
    # Original Frontend templates
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('menu/', views.menu, name='menu'),
    path('reservations/', views.reservations, name='reservations'),
    path('bookings/', views.bookings_json, name='bookings_json'),
    path('bookings/<str:date>/', views.bookings_by_date_json, name='bookings_by_date_json'),
    path('reservations_by_date/', views.reservations_by_date, name='reservations_by_date'),

    # Rest API Routes
    path('api/register/', views.register),
    path('api/api-token-auth/', obtain_auth_token),
    path('api/menu/', views.MenuItemsView.as_view()),
    path('api/menu/<int:pk>', views.SingleMenuItemView.as_view()),
    path('api/booking/', include(router.urls)),
]