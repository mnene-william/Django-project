from django.shortcuts import render, redirect
from .models import *
from .forms import *
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from .serializers import *


def home(request):
    context = {'name':'world'}
    return render(request, 'home.html', context)

def about(request):
    context = {'name':'about'}
    return render(request, 'about.html', context)

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student.html', {'students':students})

def add_pet(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save()
            pet.save()
            return redirect('pet_list')
    else:
        form = PetForm()
    return render(request, 'add_pet.html', {'form': form})




def pet_list(request):
    pets = Pet.objects.all()
    return render(request, 'pet_list.html', {'pets':pets})

@api_view(['POST', 'GET'])
def add_book(request):
    if request.method == 'GET':
        book = Books.objects.all()
        serializer = BookSerializer(book, many=True)
        return Response(serializer.data)
    if request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def book_list(request, pk):
    try:
        book = Books.objects.get(pk=pk) # Corrected: use .get() instead of .all()
    except Books.DoesNotExist:
        return Response({'error': "Book not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)
    if request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data) # Corrected: use = for assignment
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'DELETE':
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)




