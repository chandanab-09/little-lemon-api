from django.contrib.auth.models import User, Group

from rest_framework import generics, filters, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.pagination import PageNumberPagination

from django_filters.rest_framework import DjangoFilterBackend

from .models import Category, MenuItem, Cart, Order
from .serializers import (
    CategorySerializer,
    MenuItemSerializer,
    CartSerializer,
    OrderSerializer
)


# -------------------------
# CATEGORY API
# -------------------------
class CategoryView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# -------------------------
# MENU ITEMS API
# -------------------------
class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    pagination_class = PageNumberPagination

    filter_backends = [
        DjangoFilterBackend,
        filters.OrderingFilter,
        filters.SearchFilter
    ]

    filterset_fields = ['category']
    ordering_fields = ['price']
    search_fields = ['title']


# Single Menu Item (PATCH support)
class SingleMenuItemView(generics.RetrieveUpdateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


# -------------------------
# CART API
# -------------------------
class CartView(generics.ListCreateAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CartItemDeleteView(generics.DestroyAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)


# -------------------------
# ORDER API
# -------------------------
class OrderView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# -------------------------
# MANAGER GROUP API
# -------------------------
class ManagerUsersView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        managers = User.objects.filter(groups__name='Manager')
        usernames = [user.username for user in managers]
        return Response(usernames)

    def post(self, request):
        username = request.data.get('username')

        if username:
            user = User.objects.get(username=username)
            group = Group.objects.get(name='Manager')
            group.user_set.add(user)

            return Response(
                {'message': 'User added to Manager group'},
                status=status.HTTP_201_CREATED
            )

        return Response(
            {'error': 'Username required'},
            status=status.HTTP_400_BAD_REQUEST
        )


# -------------------------
# DELIVERY CREW GROUP API
# -------------------------
class DeliveryCrewUsersView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        crew = User.objects.filter(groups__name='Delivery Crew')
        usernames = [user.username for user in crew]
        return Response(usernames)

    def post(self, request):
        username = request.data.get('username')

        if username:
            user = User.objects.get(username=username)
            group = Group.objects.get(name='Delivery Crew')
            group.user_set.add(user)

            return Response(
                {'message': 'User added to Delivery Crew'},
                status=status.HTTP_201_CREATED
            )

        return Response(
            {'error': 'Username required'},
            status=status.HTTP_400_BAD_REQUEST
        )