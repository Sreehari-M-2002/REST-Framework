from django.shortcuts import render
from rest_framework.views import APIView
from .models import Task
from .serializer import TaskSerializer
from rest_framework.response import Response 
from rest_framework import status

from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.generics import GenericAPIView
from rest_framework import mixins
from rest_framework.viewsets import ModelViewSet

# ------ Model View set ---------
class home(ModelViewSet):
     queryset= Task.objects.all()
     serializer_class=TaskSerializer


# ------------------- THIS IS GENERIC BASED VIEW. IT IS CLASS BASED VIEW ---------------
#Create views here
#Generic api views with mixins

# class home(GenericAPIView,
#     mixins.CreateModelMixin,
#     mixins.ListModelMixins):
#     querryset = Task.objects.all()
#     serializer_class = TaskSerializer

#     def get(self,request):
#         return self.list(request)

#     def post(self,request):
#         return self.create(request)




# ------------------ THIS IS FUNCTION BASED VIEW -------------------

# @api_view(['GET','POST'])
# def home(request):

#     if request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Resposnse({
#                 'message':'successfully s=data created',
#                 'data':serializer.data
#             },status=status.HTTP_201_CREATED)

#             return Response({
#                 'message':'all fields are required',
#                 'errors':serializer.errors
#             },status=status.HTTP_400_BAD_REQUEST)

#             get_task = Task.objects.all()
#             get_count = get_task.count()
#             serializer = TaskSerializer(get_task,many=True)








# ----------- THE BELOW CODE IS OF CLASS BASED VIEWS ---------------------------------

# class home(APIView):
#     def get(self,request):
#         get_task = Task.objects.all()
#         serializer = TaskSerializer(get_task,many=True)
#         return Response({
#             'message': 'successfully got data',
#             'data': serializer.data
#         },status=status.HTTP_200_OK)

#         def post(self,request):
#             serializer = TaskSerializer(data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({
#                     'message':'seccessfully saved data',
#                     'data': serializer.data
#                 },status=status.HTTP_201_CREATED)
#                 return Response({
#                     'message': 'successfully saved data',
#                     'errors':serializer.errors
#                  },status=status.HTTP_400_BAD_REQUEST)

class remove_student(APIView):

    def delete(sekf,request,get_id):

        try:
            student = Task.objects.get(id=get_id)
            student.delete()
            return Response({
                'message':f'The student {get_id} has deleted from database'
            },status=status.HTTP_404_OK)

        except Task.DoesNotExist:
            return Response({
                'message':f'The Student {get_id} Does Not Exist on database'
            },status=status.HTTP_404_NOT_FOUND)
            
class update_student(APIView):

    def put(self,request,id):

        try:
            get_student = Task.objects.get(id=id)
            serializer = TaskSerializer(instance=get_student, data=request.data)

            # get_student.name = request.POST.get('name')

            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message':f'The student{id} has updated',
                    'data':serializer.data
                }, status=status.HTTP_200_OK)
            
            return Response({
                'message':'something happend with the input field',
                'error':serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Task.DoesNotExist:
            return Response({
                'message':f'The id{id} does not exist on Database'
            }, status=status.HTTP_404_NOT_FOUND)
        

class get_one_student(APIView):

    def get(self,request,get_id):

        try:
            get_student = Task.objects.get(id=get_id)
            serializer = TaskSerializer(get_student)
            
            return Response({
                'message':f'The student id {get_id} has succcesfully fetched from database',
                'data':serializer.data
            }, status=status.HTTP_200_OK)
        
        except Task.DoesNotExist:
            return Response({
                'message':f'The student id{get_id} Does not exist on Database',
            }, status=status.HTTP_404_NOT_FOUND)
        

class search_data(APIView):

    def get(self, request):
        try:
            keyword = request.GET.get('q')

            get_student = Task.objects.filter(name__icontains=keyword)   

            if get_student.exists():

                serializer = TaskSerializer(get_student, many=True)

                return Response({
                    'message': f'The student "{keyword}" is present in the database',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)

            return Response({
                'message': f'The student "{keyword}" does not exist in the database'
            }, status=status.HTTP_404_NOT_FOUND)

        except Exception as e:
            return Response({
                'message': 'Something went wrong',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)