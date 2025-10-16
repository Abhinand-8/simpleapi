from django.shortcuts import render
from .models import product

from .serializer import productserilizer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.


class productview(APIView):
    def post(self,request):
        data=request.data
        serilizer=productserilizer(data=data)
        if serilizer.is_valid():
            serilizer.save()
            return Response({'status':'success','data':serilizer.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'status':'error','data':'error'},status=status.HTTP_400_BAD_REQUEST)
        
        
    def get(self,request,id=None):
        if id:
           item=product.objects.get(id=id)
           serilizer=productserilizer(item)
           return Response({'status':'success','data':serilizer.data},status=status.HTTP_200_OK)
        else:
            items=product.objects.all()
            serilizer=productserilizer(items,many=True)
            return Response({'status':'error','data':serilizer.data},status=status.HTTP_400_BAD_REQUEST)   
        
        
        
    def patch(self,request,id=None):
        item=product.objects.get(id=id)
        data=request.data
        serilizer=productserilizer(item,data=data,partial=True)
        if serilizer.is_valid():
            serilizer.save()
            return Response({'status':'success','data':serilizer.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'status':'error','data':'error'},status=status.HTTP_400_BAD_REQUEST)
        
        
    def delete(self,request,id=None):
        product.objects.get(id=id).delete()
        return Response({'status':'delete',})
