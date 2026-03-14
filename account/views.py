from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .serializers import UserSerializer, ProfileSerializer
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.views import ObtainAuthToken
from .models import Profile

class LoginUser(ObtainAuthToken):
     permission_classes = [AllowAny]

@api_view(['POST'])
@permission_classes([AllowAny])
def SignUpUser(request): 
    serializer = UserSerializer(data = request.data)
    if serializer.is_valid(): 
            user = User.objects.create_user(username = request.data['username'], password = request.data['password'])
            token = Token.objects.create(user=user)
            return Response({'token': token.key}, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def EditProfile(request):
     serializer = ProfileSerializer(data = request.data)
     if serializer.is_valid():
          serializer.save(user = request.user)
          return Response({'succesfully edited profile'})
     else:
          return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def GetProfile(request):
     try:
         serializer = ProfileSerializer(request.user.profile)
     except Profile.DoesNotExist:
          return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
     return Response(serializer.data)