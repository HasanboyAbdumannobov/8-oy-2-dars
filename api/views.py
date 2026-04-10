from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Brand, Automobile


from .serializers import BrandSerializer, AutomobileSerializer


class BrandView(APIView):
    
    
    def get(self, request, pk=None):
        
        if pk:
            brand = Brand.objects.get(pk=pk)
            serializer = BrandSerializer(brand)
            
            return Response(serializer.data)

        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many=True)
        
        
        return Response(serializer.data)
    
    
    
    
    

    def post(self, request):
        serializer = BrandSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    
    



    def put(self, request, pk):
        brand = Brand.objects.get(pk=pk)
        serializer = BrandSerializer(brand, data=request.data)
        
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    
    
    
    
    

    def patch(self, request, pk):
        brand = Brand.objects.get(pk=pk)
        serializer = BrandSerializer(brand, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        
        return Response(serializer.errors)
    
    
    
    


class AutomobileView(APIView):
    
    
    def get(self, request, pk=None):
        
        if pk:
            automobile = Automobile.objects.get(pk=pk)
            serializer = AutomobileSerializer(automobile)
            
            
            return Response(serializer.data)

        automobiles = Automobile.objects.all()
        serializer = AutomobileSerializer(automobiles, many=True)
        
        return Response(serializer.data)





    def post(self, request):
        serializer = AutomobileSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    
    
    
    

    def put(self, request, pk):
        automobile = Automobile.objects.get(pk=pk)
        
        serializer = AutomobileSerializer(automobile, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)





    def patch(self, request, pk):
        automobile = Automobile.objects.get(pk=pk)
        serializer = AutomobileSerializer(automobile, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)