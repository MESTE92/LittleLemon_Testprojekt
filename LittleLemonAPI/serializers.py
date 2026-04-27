from rest_framework import serializers
from django.contrib.auth.models import User
from .models import MenuItem, Category, Cart, Order, OrderItem, Reservation


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'slug', 'title']


class MenuItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = MenuItem
        fields = ['id', 'title', 'price', 'featured', 'category', 'category_id']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class CartSerializer(serializers.ModelSerializer):
    menuitem = MenuItemSerializer(read_only=True)
    menuitem_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'menuitem', 'menuitem_id', 'quantity', 'unit_price', 'price']
        read_only_fields = ['unit_price', 'price']

    def create(self, validated_data):
        menuitem = MenuItem.objects.get(id=validated_data['menuitem_id'])
        validated_data['unit_price'] = menuitem.price
        validated_data['price'] = menuitem.price * validated_data['quantity']
        return super().create(validated_data)


class OrderItemSerializer(serializers.ModelSerializer):
    menuitem = MenuItemSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'menuitem', 'quantity', 'unit_price', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = UserSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'delivery_crew', 'status', 'total', 'date', 'created_at', 'items']
        read_only_fields = ['created_at']


class StaffReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ['id', 'name', 'email', 'phone', 'date', 'time', 'guests', 'notes', 'status', 'created_at']
        read_only_fields = ['id', 'created_at']


class ReservationSerializer(serializers.ModelSerializer):
    available_seats = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Reservation
        fields = [
            'id', 'name', 'email', 'phone', 'date', 'time',
            'guests', 'notes', 'status', 'created_at', 'available_seats',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'available_seats']

    def get_available_seats(self, obj):
        return Reservation.get_available_seats(obj.date, obj.time)

    def validate(self, data):
        date = data.get('date')
        time = data.get('time')
        guests = data.get('guests')
        if date and time and guests is not None:
            available = Reservation.get_available_seats(date, time)
            if guests > available:
                raise serializers.ValidationError(
                    f'Not enough seats available. Only {available} seats left for this time slot.'
                )
        return data
