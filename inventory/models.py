from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Category(models.Model):
    
    name = models.CharField(max_length=100, verbose_name="Category Name")
    description = models.TextField(blank=True, null=True, verbose_name="Description")

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Supplier(models.Model):
    
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    contact_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="Contact Person")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Phone")

    class Meta:
        verbose_name = "Supplier"
        verbose_name_plural = "Suppliers"

    def __str__(self):
        return self.company_name

class Product(models.Model):
   
    name = models.CharField(max_length=200, verbose_name="Product Name")
    sku = models.CharField(max_length=50, unique=True, verbose_name="SKU / Barcode")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    stock = models.IntegerField(default=0, verbose_name="Current Stock")
    critical_level = models.IntegerField(default=5, verbose_name="Critical Stock Level")
    
    
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', verbose_name="Category")
    suppliers = models.ManyToManyField(Supplier, related_name='products', verbose_name="Suppliers")

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
        return f"{self.name} ({self.sku})"

class StockMovement(models.Model):
    
    MOVEMENT_TYPES = (
        ('IN', 'Stock In (Addition)'),
        ('OUT', 'Stock Out (Reduction)'),
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='movements', verbose_name="Product")
    movement_type = models.CharField(max_length=3, choices=MOVEMENT_TYPES, verbose_name="Movement Type")
    quantity = models.IntegerField(verbose_name="Quantity")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Transaction Date")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Performed By")

    class Meta:
        verbose_name = "Stock Movement"
        verbose_name_plural = "Stock Movements"

    def __str__(self):
        return f"{self.product.name} - {self.get_movement_type_display()} (+/- {self.quantity})"

class AuditLog(models.Model):

    action = models.CharField(max_length=100, verbose_name="Action Performed")
    details = models.TextField(verbose_name="Action Details")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Log Date")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="User")

    class Meta:
        verbose_name = "System Log"
        verbose_name_plural = "System Logs"

    def __str__(self):
        return f"{self.action} - {self.timestamp.strftime('%d/%m/%Y %H:%M')}"
    

@receiver(post_save, sender=StockMovement)
def update_product_stock(sender, instance, created, **kwargs):
    
    if created:
        if instance.movement_type == 'IN':
            instance.product.stock += instance.quantity
        elif instance.movement_type == 'OUT':
            instance.product.stock -= instance.quantity
        
        instance.product.save()