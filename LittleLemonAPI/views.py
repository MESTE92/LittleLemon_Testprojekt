from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User, Group
from django.shortcuts import get_object_or_404
from django.utils import timezone
import datetime

from .models import MenuItem, Cart, Order, OrderItem, Category, Reservation
from .serializers import (
    MenuItemSerializer, UserSerializer,
    CartSerializer, OrderSerializer, CategorySerializer,
    ReservationSerializer, StaffReservationSerializer,
)

THREE_HOURS = datetime.timedelta(hours=3)


def is_manager(user):
    return user.groups.filter(name='Manager').exists()

def is_manager_or_admin(user):
    return user.is_staff or is_manager(user)

def is_delivery_crew(user):
    return user.groups.filter(name='Delivery crew').exists()


# ── Categories ──────────────────────────────────────────────

class CategoriesView(APIView):
    def get_permissions(self):
        if self.request.method == 'GET':
            return []
        return [IsAuthenticated()]

    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# ── Menu Items ──────────────────────────────────────────────

class MenuItemsView(APIView):
    def get_permissions(self):
        if self.request.method == 'GET':
            return []
        return [IsAuthenticated()]

    def get(self, request):
        items = MenuItem.objects.select_related('category').all()
        category = request.query_params.get('category')
        featured = request.query_params.get('featured')
        search = request.query_params.get('search')
        ordering = request.query_params.get('ordering')
        if category:
            items = items.filter(category__title=category)
        if featured:
            items = items.filter(featured=featured)
        if search:
            items = items.filter(title__icontains=search)
        if ordering:
            items = items.order_by(ordering)
        perpage = int(request.query_params.get('perpage', 10))
        page = int(request.query_params.get('page', 1))
        start = (page - 1) * perpage
        items = items[start:start + perpage]
        serializer = MenuItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        serializer = MenuItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def put(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        return Response({'message': 'Method not allowed on collection'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def patch(self, request):
        return self.put(request)

    def delete(self, request):
        return self.put(request)


class SingleMenuItemView(APIView):
    def get_permissions(self):
        if self.request.method == 'GET':
            return []
        return [IsAuthenticated()]

    def get(self, request, pk):
        item = get_object_or_404(MenuItem, pk=pk)
        serializer = MenuItemSerializer(item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        item = get_object_or_404(MenuItem, pk=pk)
        serializer = MenuItemSerializer(item, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        item = get_object_or_404(MenuItem, pk=pk)
        serializer = MenuItemSerializer(item, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        item = get_object_or_404(MenuItem, pk=pk)
        item.delete()
        return Response({'message': 'Deleted'}, status=status.HTTP_200_OK)

    def post(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        return Response({'message': 'Method not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


# ── User Group Management ───────────────────────────────────

class ManagersView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        managers = User.objects.filter(groups__name='Manager')
        serializer = UserSerializer(managers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        username = request.data.get('username')
        user = get_object_or_404(User, username=username)
        manager_group = Group.objects.get(name='Manager')
        manager_group.user_set.add(user)
        return Response({'message': f'{username} added to Manager group'}, status=status.HTTP_201_CREATED)


class ManagersSingleView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, userId):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        user = get_object_or_404(User, id=userId)
        manager_group = Group.objects.get(name='Manager')
        manager_group.user_set.remove(user)
        return Response({'message': 'User removed from Manager group'}, status=status.HTTP_200_OK)


class DeliveryCrewView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        crew = User.objects.filter(groups__name='Delivery crew')
        serializer = UserSerializer(crew, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        username = request.data.get('username')
        user = get_object_or_404(User, username=username)
        delivery_group = Group.objects.get(name='Delivery crew')
        delivery_group.user_set.add(user)
        return Response({'message': f'{username} added to Delivery crew'}, status=status.HTTP_201_CREATED)


class DeliveryCrewSingleView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, userId):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        user = get_object_or_404(User, id=userId)
        delivery_group = Group.objects.get(name='Delivery crew')
        delivery_group.user_set.remove(user)
        return Response({'message': 'User removed from Delivery crew'}, status=status.HTTP_200_OK)


# ── Cart ────────────────────────────────────────────────────

class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart_items = Cart.objects.filter(user=request.user).select_related('menuitem')
        serializer = CartSerializer(cart_items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        menuitem_id = request.data.get('menuitem_id')
        quantity = int(request.data.get('quantity', 1))
        try:
            cart_item = Cart.objects.get(user=request.user, menuitem_id=menuitem_id)
            cart_item.quantity += quantity
            cart_item.price = cart_item.unit_price * cart_item.quantity
            cart_item.save()
            serializer = CartSerializer(cart_item)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Cart.DoesNotExist:
            serializer = CartSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

    def delete(self, request):
        Cart.objects.filter(user=request.user).delete()
        return Response({'message': 'Cart cleared'}, status=status.HTTP_200_OK)


class SingleCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
        quantity = int(request.data.get('quantity', cart_item.quantity))
        if quantity <= 0:
            cart_item.delete()
            return Response({'message': 'Item removed'}, status=status.HTTP_200_OK)
        cart_item.quantity = quantity
        cart_item.price = cart_item.unit_price * quantity
        cart_item.save()
        serializer = CartSerializer(cart_item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
        cart_item.delete()
        return Response({'message': 'Item removed'}, status=status.HTTP_200_OK)


# ── Orders ──────────────────────────────────────────────────

class OrderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if is_manager_or_admin(request.user):
            orders = Order.objects.all()
        elif is_delivery_crew(request.user):
            orders = Order.objects.filter(delivery_crew=request.user)
        else:
            orders = Order.objects.filter(user=request.user)
        ordering = request.query_params.get('ordering')
        if ordering:
            orders = orders.order_by(ordering)
        perpage = int(request.query_params.get('perpage', 10))
        page = int(request.query_params.get('page', 1))
        start = (page - 1) * perpage
        orders = orders[start:start + perpage]
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if is_manager_or_admin(request.user) or is_delivery_crew(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        cart_items = Cart.objects.filter(user=request.user)
        if not cart_items.exists():
            return Response({'message': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        total = sum(item.price for item in cart_items)
        order = Order.objects.create(
            user=request.user,
            total=total,
            date=datetime.date.today()
        )
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                menuitem=cart_item.menuitem,
                quantity=cart_item.quantity,
                unit_price=cart_item.unit_price,
                price=cart_item.price,
            )
        cart_items.delete()
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SingleOrderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, orderId):
        if is_manager_or_admin(request.user) or is_delivery_crew(request.user):
            order = get_object_or_404(Order, id=orderId)
        else:
            order = get_object_or_404(Order, id=orderId, user=request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, orderId):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        order = get_object_or_404(Order, id=orderId)
        if order.created_at and timezone.now() - order.created_at > THREE_HOURS:
            return Response({'message': 'Order is locked (older than 3 hours)'}, status=status.HTTP_403_FORBIDDEN)
        serializer = OrderSerializer(order, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, orderId):
        order = get_object_or_404(Order, id=orderId)
        if order.created_at and timezone.now() - order.created_at > THREE_HOURS:
            return Response({'message': 'Order is locked (older than 3 hours)'}, status=status.HTTP_403_FORBIDDEN)
        if is_manager_or_admin(request.user):
            serializer = OrderSerializer(order, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        elif is_delivery_crew(request.user):
            if order.delivery_crew != request.user:
                return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
            new_status = request.data.get('status')
            if new_status not in [0, 1, '0', '1', True, False]:
                return Response({'message': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
            order.status = bool(int(new_status))
            order.save()
            return Response({'message': 'Status updated'}, status=status.HTTP_200_OK)
        else:
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)

    def delete(self, request, orderId):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        order = get_object_or_404(Order, id=orderId)
        order.delete()
        return Response({'message': 'Order deleted'}, status=status.HTTP_200_OK)


# ── Reservations ─────────────────────────────────────────────

class ReservationView(APIView):
    def get_permissions(self):
        if self.request.method == 'POST':
            return []
        return [IsAuthenticated()]

    def get(self, request):
        if is_manager_or_admin(request.user) or is_delivery_crew(request.user):
            reservations = Reservation.objects.all().order_by('-created_at')
        else:
            reservations = Reservation.objects.filter(user=request.user).order_by('-created_at')
        serializer = ReservationSerializer(reservations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ReservationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user if request.user.is_authenticated else None
        serializer.save(user=user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SingleReservationView(APIView):
    permission_classes = [IsAuthenticated]

    def _check_staff(self, user):
        return is_manager_or_admin(user) or is_delivery_crew(user)

    def get(self, request, pk):
        if not self._check_staff(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        reservation = get_object_or_404(Reservation, pk=pk)
        serializer = StaffReservationSerializer(reservation)
        return Response(serializer.data)

    def patch(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        reservation = get_object_or_404(Reservation, pk=pk)
        if Reservation.is_slot_expired(reservation.date, reservation.time):
            return Response({'message': 'Reservation is locked (slot is more than 3 hours in the past)'}, status=status.HTTP_403_FORBIDDEN)
        serializer = StaffReservationSerializer(reservation, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        if not is_manager_or_admin(request.user):
            return Response({'message': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        reservation = get_object_or_404(Reservation, pk=pk)
        if Reservation.is_slot_expired(reservation.date, reservation.time):
            return Response({'message': 'Reservation is locked (slot is more than 3 hours in the past)'}, status=status.HTTP_403_FORBIDDEN)
        reservation.delete()
        return Response({'message': 'Deleted'}, status=status.HTTP_200_OK)


class StaffMeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if user.is_staff:
            role = 'admin'
        elif is_manager(user):
            role = 'manager'
        elif is_delivery_crew(user):
            role = 'delivery_crew'
        else:
            role = 'customer'
        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'role': role,
        })


class AvailableSeatsView(APIView):
    permission_classes = []

    def get(self, request):
        date_str = request.query_params.get('date')
        time_str = request.query_params.get('time')
        if not date_str or not time_str:
            return Response(
                {'error': 'Both date and time parameters are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            date = datetime.date.fromisoformat(date_str)
            time = datetime.time.fromisoformat(time_str)
        except ValueError:
            return Response(
                {'error': 'Invalid date or time format. Use YYYY-MM-DD and HH:MM.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        available = Reservation.get_available_seats(date, time)
        return Response({
            'available_seats': available,
            'total_seats': Reservation.TOTAL_SEATS,
            'date': date_str,
            'time': time_str,
        }, status=status.HTTP_200_OK)
