from django.urls import path, include

from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from accounts.views import RegisterView, AddressViewSet

router = routers.DefaultRouter()
# router.register('register', RegisterView, basename='register')
#
#
# urlpatterns = [
#     path('',include(router.urls)),
#     path('signup/', RegisterView.as_view()),
#     path('signin/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
#
# ]
#
#

router.register('addresses', AddressViewSet, basename='addresses')

urlpatterns = [
path('', include(router.urls)),

# Authentication endpoints
path('signup/', RegisterView.as_view(), name='signup'),
path('signin/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

]