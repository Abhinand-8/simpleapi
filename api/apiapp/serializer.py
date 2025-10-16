from rest_framework import serializers
from .models import product

class productserilizer(serializers.ModelSerializer):
    name=serializers.CharField(max_length=20)
    quantity=serializers.IntegerField()
    
    price=serializers.IntegerField()
    
    class Meta:
        model=product
        fields=('__all__')
        
        
        # django-cors-headers