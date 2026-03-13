from .serializers import WorkoutSessionSerializer, ExerciseLogSerializer
from .models import WorkoutSession, ExerciseLog
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
def GetWorkout(request):
    get_workout = WorkoutSession.objects.filter(user = request.user)
    serializer = WorkoutSessionSerializer(get_workout, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def AddWorkout(request):
    AddId = request.data.copy()
    AddId['user'] = request.user.id
    serializer = WorkoutSessionSerializer(data = AddId)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Add workout session successfully'})
    else:
        if WorkoutSession.objects.filter(date=request.data['date']).exists():
            return Response({'message': 'This day was added!'})
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['PUT'])
def EditWorkout(request):
    try:
        UserWorkout = WorkoutSession.objects.get(date = request.data['date'], user = request.user)
    except WorkoutSession.DoesNotExist:
        return Response({'message':'No found this day!'},status=status.HTTP_404_NOT_FOUND)
    Add_id = request.data.copy()
    Add_id['user'] = request.user.id
    serializer = WorkoutSessionSerializer(UserWorkout, data = Add_id)
    if serializer.is_valid():
        serializer.save(user = request.user)
        return Response({'message':'Edit workout session successfully!'})
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET'])
def GetExerciseLog(request, date):
    try:
        workout = WorkoutSession.objects.get(user = request.user, date = date)
        excercise = ExerciseLog.objects.filter(session = workout)
    except WorkoutSession.DoesNotExist:
        return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
    except ExerciseLog.DoesNotExist: 
        return Response({'message': 'No found information'}, status=status.HTTP_400_BAD_REQUEST)
    serializer = ExerciseLogSerializer(excercise, many = True)
    return Response(serializer.data)

@api_view(['POST'])
def AddExerciseLog(request, date):
    try:
        UserWorkout = WorkoutSession.objects.get(user = request.user, date = date)
    except WorkoutSession.DoesNotExist:
        return Response({'message': 'Not found information'}, status=status.HTTP_400_BAD_REQUEST)
    excercise = request.data.copy()
    excercise['session'] = UserWorkout.id
    serializer = ExerciseLogSerializer(data = excercise)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Add excercise log on '+date+'  successfully'}, status=status.HTTP_201_CREATED)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def EditExcerciseLog(request,date, id):
    try:
        UserWorkout = WorkoutSession.objects.get(user = request.user, date = date)
        Userexcercise = ExerciseLog.objects.get(session = UserWorkout, id = id)
    except WorkoutSession.DoesNotExist:
        return Response({'message': 'Does not found information'})
    UserData = request.data.copy()
    UserData['session'] = UserWorkout.id
    serializer = ExerciseLogSerializer(Userexcercise, data = UserData)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'Edit excercise successfully'})
    else:
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)