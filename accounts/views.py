from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView

from .serializers import RegisterSerializer, LoginSerializer, ProfileSerializerV1, ProfileSerializerV2
from .models import Profile
from .permissions import IsSelfProfile
from .throttles import StrictProfileThrottle

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class JWTLoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })

class BaseProfileView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsSelfProfile]
    throttle_classes = [StrictProfileThrottle]  # tighter limit to demonstrate 429

    def get_object(self):
        return Profile.objects.get(user=self.request.user)

class ProfileViewV1(BaseProfileView):
    serializer_class = ProfileSerializerV1

class ProfileViewV2(BaseProfileView):
    serializer_class = ProfileSerializerV2
