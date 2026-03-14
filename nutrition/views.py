from django.db.models import Sum
from .serializers import NutritionSerializer
from .models import NutritionDaily
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def AddNutrition(request):
    request.data['user'] = request.user.id
    serializer = NutritionSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save(user = request.user)
        return Response({'message': 'Add nutrition successfully!'})
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def GetNutrition(request):
    try:
        nutrition = NutritionDaily.objects.filter(user = request.user)
        nutrition = nutrition.order_by('-Date','-Calories')
    except NutritionDaily.DoesNotExist:
        return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
    serializer = NutritionSerializer(nutrition, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def TotalNutrition(request,date):
    try:
        nutrition = NutritionDaily.objects.filter(user = request.user, Date = date).aggregate(TotalCalo = Sum('Calories'), TotalProtein=Sum('Proteins'))
    except NutritionDaily.DoesNotExist:
        return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
    return Response({'Total Calories': nutrition['TotalCalo'] or 0, 'Total Proteins': nutrition['TotalProtein'] or 0})
@api_view(['PUT'])
def EditNutrition(request, date, id):
    try:
        nutrition = NutritionDaily.objects.get(user = request.user, Date = date, id = id)
    except NutritionDaily.DoesNotExist:
        return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
    request.data['user'] = request.user.id
    serializer = NutritionSerializer(nutrition, data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Edit nutrition successfully!'})
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
