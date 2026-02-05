from django.contrib import admin
from .models import Product, Order, OrderItem, Rating


# -------------------------
# PRODUCT ADMIN
# -------------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'size', 'created_at')
    list_filter = ('size',)
    search_fields = ('name', 'tags')


# -------------------------
# INLINE FOR ORDER ITEMS
# -------------------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


# -------------------------
# ORDER ADMIN
# -------------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'status')
    inlines = [OrderItemInline]


# -------------------------
# ORDER ITEM DIRECT REGISTER
# -------------------------
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity')


# -------------------------
# RATING ADMIN
# -------------------------
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'score')
    list_filter = ('score',)
    search_fields = ('user__username', 'product__name')
