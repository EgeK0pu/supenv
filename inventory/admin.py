from django.contrib import admin
from .models import Category, Supplier, Product, StockMovement, AuditLog

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'category', 'stock', 'critical_level', 'price')
    search_fields = ('name', 'sku')
    list_filter = ('category',)

admin.site.register(Category)
admin.site.register(Supplier)
admin.site.register(StockMovement)
admin.site.register(AuditLog)