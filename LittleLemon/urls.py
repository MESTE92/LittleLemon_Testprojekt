from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('LittleLemonAPI.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
    path('', TemplateView.as_view(template_name='LittleLemon Wallpaper.html')),
    path('home/', TemplateView.as_view(template_name='index.html')),
    path('menu/', TemplateView.as_view(template_name='menu.html')),
    path('reservation/', TemplateView.as_view(template_name='reservation.html')),
    path('login-page/', TemplateView.as_view(template_name='login.html')),
    path('register-page/', TemplateView.as_view(template_name='register.html')),
    path('cart-page/', TemplateView.as_view(template_name='cart.html')),
    path('orders-page/', TemplateView.as_view(template_name='orders.html')),
    path('staff/', TemplateView.as_view(template_name='staff_login.html')),
    path('staff/dashboard/', TemplateView.as_view(template_name='staff_dashboard.html')),
]
