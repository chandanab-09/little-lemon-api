from django.urls import path

from .views import (
    CategoryView,
    MenuItemsView,
    SingleMenuItemView,
    CartView,
    CartItemDeleteView,
    OrderView,
    ManagerUsersView,
    DeliveryCrewUsersView,
)

urlpatterns = [
    # Categories
    path('categories', CategoryView.as_view()),

    # Menu Items
    path('menu-items', MenuItemsView.as_view()),
    path('menu-items/<int:pk>', SingleMenuItemView.as_view()),

    # Cart
    path('cart/menu-items', CartView.as_view()),
    path('cart/menu-items/<int:pk>', CartItemDeleteView.as_view()),

    # Orders
    path('orders', OrderView.as_view()),



    # Groups
    path('groups/manager/users', ManagerUsersView.as_view()),
    path('groups/delivery-crew/users', DeliveryCrewUsersView.as_view()),
]