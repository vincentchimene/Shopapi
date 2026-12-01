from rest_framework import serializers
from .models import Product, Category, Cart, CartItem, Review


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name','description','price','sku']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

class CategoryDetailSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True)
    class Meta:
        model = Category
        fields = ['id','name','products']

class CartSerializer(serializers.ModelSerializer):
    product = ProductSerializer()
    total_price = serializers.SerializerMethodField(
        method_name='get_total_price'
    )
    class Meta:
        model = CartItem
        fields = ['product','quantity','total_price']

        def get_total_price(self, item: CartItem):
            return item.quantity * item.product.price


class CartItemSerializer(serializers.ModelSerializer):
    cart_id = serializers.UUIDField(read_only=True)
    items = CartSerializer(many=True)
    cart_item_total_price = serializers.SerializerMethodField(
        method_name= 'get_cart_item_total_price'
    )

    class Meta:
        model = Cart
        fields = ['cart_id','items','cart_item_total_price']

    def get_cart_total_price(self, cart: Cart):
        total = 0

        for item in cart.items.all():
            total += item.product.price * item.quantity

        return total

class ProductReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        read_only_fields = ['user','product']
        fields = ['rating', 'comment', 'product', 'user']

    def create(self, validated_data):
        product_id = self.context['product']
        user = self.context['user']
        return Review.objects.create(user=user, product_id=product_id, **validated_data)
