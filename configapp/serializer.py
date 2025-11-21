from rest_framework import serializers
from configapp.models import Products, Suppliers, Category


# class ActorSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = Actor
#         fields = '__all__'
#
# class MovieSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = Movie
#         fields = '__all__'

class ProductsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = '__all__'

class SuppliersSerializers(serializers.ModelSerializer):
    class Meta:
        model = Suppliers
        fields = '__all__'

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

