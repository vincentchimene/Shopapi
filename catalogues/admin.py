from django.contrib import admin

from catalogues.models import Product, Category, Inventory


# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name','description','price','category','sku','is_active']
    list_filter = ['name','description','price','sku']
    search_fields = ['name','description','price']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    prepopulated_fields = {'slug':('name',)}


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['quantity_on_hand','quantity_in_stock','low_stock_threshold','updated_at']


class CartAdmin(admin.ModelAdmin):
    list_display = ['product','quantity_in_stock','updated_at']
