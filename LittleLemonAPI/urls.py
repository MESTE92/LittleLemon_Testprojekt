from django.urls import path
from . import views

urlpatterns = [
    path('categories', views.CategoriesView.as_view()),
    path('menu-items', views.MenuItemsView.as_view()),
    path('menu-items/<int:pk>', views.SingleMenuItemView.as_view()),
    path('groups/manager/users', views.ManagersView.as_view()),
    path('groups/manager/users/<int:userId>', views.ManagersSingleView.as_view()),
    path('groups/delivery-crew/users', views.DeliveryCrewView.as_view()),
    path('groups/delivery-crew/users/<int:userId>', views.DeliveryCrewSingleView.as_view()),
    path('cart/menu-items', views.CartView.as_view()),
    path('cart/menu-items/<int:pk>', views.SingleCartItemView.as_view()),
    path('orders', views.OrderView.as_view()),
    path('orders/<int:orderId>', views.SingleOrderView.as_view()),
    path('reservations/available-seats', views.AvailableSeatsView.as_view()),
    path('reservations', views.ReservationView.as_view()),
    path('reservations/<int:pk>', views.SingleReservationView.as_view()),
    path('staff/me', views.StaffMeView.as_view()),
]
