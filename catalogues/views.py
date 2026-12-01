from typing import Sequence

from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.viewsets import ModelViewSet, GenericViewSet

from .serializers import ProductSerializer, CategorySerializer, CategoryDetailSerializer, CartSerializer, ProductReviewSerializer
from .models import Product, Category, Cart, Review, CartItem
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, RetrieveAPIView
from django.shortcuts import get_object_or_404


# @api_view(['GET'])
# def product_list(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products, many=True)
#     return Response(serializer.data, status=status.HTTP_200_OK)

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all().filter(is_active=True)
    serializer_class = ProductSerializer


    def get_permissions(self):
        if self.request.method in ['GET','HEAD', 'OPTIONS']:
            return [AllowAny()]
        return [IsAdminUser()]

class ProductDetailViewSet(ModelViewSet):
    queryset = Product.objects.all()

class CategoryListView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]

# class ProductListCategoryView(RetrieveAPIView):
#     serializer_class = CategorySerializer
#
#     def get_queryset(self):
#         category_id = self.kwargs['category_id']


@api_view(['GET'])
@permission_classes([AllowAny])
def get_product_by_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    serializer = CategoryDetailSerializer(category)
    return Response(serializer.data, status=status.HTTP_200_OK)

class CartViewSet(CreateModelMixin, RetrieveModelMixin, GenericViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [AllowAny]

class ReviewViewSet(ModelViewSet):
    serializer_class = ProductReviewSerializer
    #queryset = Review.objects.all()
    def get_queryset(self):
        return Review.objects.filter(product_id=self.kwargs['product_pk'])


    def get_permissions(self):
        if self.request.method in ['GET','HEAD', 'OPTIONS']:
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_serializer_context(self):
        return {'user': self.request.user, 'product': self.kwargs['product_pk']}
#     lets go again


