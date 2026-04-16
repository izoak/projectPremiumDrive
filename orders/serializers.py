from rest_framework import serializers
from .models import Order, Review


# ModelSerializer — автоматически берёт поля из модели
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'car_name', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']


# Serializer — ручное описание полей
class ReviewSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    car_name = serializers.CharField(max_length=255)
    text = serializers.CharField()
    rating = serializers.IntegerField(min_value=1, max_value=5)
    created_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        return Review.objects.create(**validated_data)