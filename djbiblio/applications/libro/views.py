from django.shortcuts import render
from rest_framework.views import APIView
# Create your views here.
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView
from applications.libro.models import Autor, Libro, Editorial
from .serializers import (
    AutorSerializer,
    LibroSerializer, 
    PaginationSerializer,
    EditorialSerializer)
from rest_framework.response import Response
from applications.libro.models import Editorial

class lista_autores(ListAPIView):
    # queryset = Autor.objects.all() # Esto se transforma en sintaxis SQL
    serializer_class = AutorSerializer

    def get(self, request, *args, **kwargs): # Esto sera lo que se obtenga por encima de cualquier otra función, es por eso que parece el resultado de esta función por sobre get_queryset
        return self.list(request, *args, **kwargs)

    def get_queryset(self):
        # query_set = Autor.objects.all() -> Select * from Autor
        query_set = Autor.objects.listar_autores_nacionalidad('Mexicana')
        return query_set
    
class FiltraAutores(ListAPIView):
    serializer_class = AutorSerializer

    def get_queryset(self):
        nacionalidad = self.kwargs["nacionalidad"]
        print(f"Buscando nacionalidad: {nacionalidad}")
        query_set = Autor.objects.listar_autores_nacionalidad(nacionalidad)
        return query_set
    
class FiltraPorNumero(ListAPIView):
    serializer_class= AutorSerializer
    
    def get_queryset(self):
        pais = self.kwargs["pais"]
        print(f"Buscando pais: {pais}")
        query_set = Autor.objects.listar_autores_nacionalidad("Mexicana")
        return query_set
    
class ListarLibrosPosteriores(ListAPIView):
    serializer_class = LibroSerializer
    
    def get_queryset(self):
        year = self.kwargs["year"]
        query_set = Libro.objects.listar_libros_posteriores_año(year)
        return query_set
    
    
class LibrosPorTitulo(ListAPIView):
    serializer_class = LibroSerializer
    def get_queryset(self):
        kword = self.request.query_params.get("titulo", "")
        query_set = Libro.objects.libros_por_titulo(kword)
        return query_set
    
class FiltrarLibros(ListAPIView):
    serializer_class = LibroSerializer
    def get_queryset(self):
        kword = self.request.query_params.get("titulo", "")
        año = self.request.query_params.get("ano", 1990)
        query_set = Libro.objects.filtrar_libros(kword, año)
        return query_set
        
class LibrosAutor(ListAPIView):
    serializer_class = LibroSerializer
    pagination_class = PaginationSerializer
    
    def get_queryset(self):
        autor_name= self.request.query_params.get('autor_name', "")
        pagina = self.request.query_params.get('page', "")
        if pagina == "":
            pagina = 1
        query_set = Libro.objects.filtrar_libros_por_autor(autor_name)
        return query_set
    
    
class DetailAutor(RetrieveAPIView):
    serializer_class = AutorSerializer
    query_set = Autor.objects.all()
    
    def get_queryset(self):
        return self.query_set
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
class GuardarEditorial(APIView):
    
    def post(self, request):
        name = request.data["name"]
        print('='*5 + "Estamos en el post" + "="*5)
        print(request)
        print(self.request.data)
        print('*'*10)
        print(request.data['name'])
        return Response({"status": "ok, en post"})
    
    # def get(self, request):
    #     print("Estamos en el get")
    #     print(request)
    #     return Response({"status": "ok, en get"})
    
    # def delete(self, request):
    #     print("Estamos en el delete")
    #     print(request)
    #     return Response({"status": "ok, en delete"})
    
class SaludoPostman(APIView):
    def get(self, request):
        print("estamos en el get")
        print(request)
        return Response({'status': 'ok GET'})
    
    def post(self, request):
        print("estamos en el post")
        print(self.request.data)
        return Response({'status': 'ok POST'})
    
    
class SaveEditorial(APIView): # forma no recomendable de guardar información

    def post(self, request):
        print("estamos en el post")
        print(self.request.data)
        print(request.data["name"])
        name = request.data["name"]
        Editorial.objects.create(
            nombre= name
        )
        return Response({'status': 'ok POST'})
    
class RegistrarEditorial(CreateAPIView):
    serializer_class = EditorialSerializer
    queryset = Editorial.objects.all()
    