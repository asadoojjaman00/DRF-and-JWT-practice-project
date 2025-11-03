from rest_framework.decorators import api_view
from .models import Task
from .serializers import TodoSerializers
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET', 'POST'])
def TodoView(request):
    if request.method == 'GET':
    
        task = Task.objects.all()
        serializer = TodoSerializers(task, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = TodoSerializers(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.errors , status = status.HTTP_400_BAD_REQUEST)
    

@api_view(['PUT'])
def TodoUpdate(request, pk):
    if request.method == 'PUT':
        try:
            task = Task.objects.get(pk = pk)
        except Task.DoesNotExist:
            return Response({"error":"does not exist"}, status= status.HTTP_404_NOT_FOUND)
        serializer = TodoSerializers(instance = task ,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def indexTodo(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({'error':'not exist at yet'}, status= status.HTTP_404_NOT_FOUND)

    serializer = TodoSerializers(task)
    return Response(serializer.data, status=status.HTTP_200_OK)
