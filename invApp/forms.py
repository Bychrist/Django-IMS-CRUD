from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'  #['name', 'sku', 'supplier', 'price', 'quantity']
        labels = {
            
            'product_id': 'Product ID',
            'name': 'Product Name',
            'sku': 'SKU',
            'supplier': 'Supplier',
            'price': 'Price',
            'quantity': 'Quantity',
            }
        widgets = {
            'product_id': forms.NumberInput(attrs={'placeholder':'e.g 1','class': 'form-control'}),
            'name': forms.TextInput(attrs={'placeholder':'e.g Laptop','class': 'form-control'}),
            'sku': forms.TextInput(attrs={'placeholder':'e.g LAP123','class': 'form-control'}),
            'supplier': forms.TextInput(attrs={'placeholder':'e.g TechSupplier','class': 'form-control'}),
            'price': forms.NumberInput(attrs={'placeholder':'e.g 999.99','class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'placeholder':'e.g 10','class': 'form-control'}),
            }