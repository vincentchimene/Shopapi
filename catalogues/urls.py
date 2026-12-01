from unicodedata import category

from django.urls import path, include
from .views import  get_product_by_category, ProductViewSet, CartViewSet, ReviewViewSet
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers



router = DefaultRouter()
router.register('products', ProductViewSet, basename='products')

router.register('carts', CartViewSet, basename='carts')
product_router = routers.NestedDefaultRouter(router, 'products', lookup='product')
product_router.register('reviews', ReviewViewSet, basename='product-reviews')

urlpatterns = [

    path('', include(router.urls)),

    path('categories/<slug:slug>/', get_product_by_category, name='product_list_by_category'),
    path('', include(product_router.urls)),

]

# urlpatterns += router.urls