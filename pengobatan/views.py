from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from rest_framework import viewsets
from .models import Pasien, Dokter, Diagnosa, Obat, Pengobatan
from .serializers import PasienSerializer, DokterSerializer, DiagnosaSerializer, ObatSerializer, PengobatanSerializer

class PasienViewSet(viewsets.ModelViewSet):
    queryset = Pasien.objects.all()
    serializer_class = PasienSerializer


class DokterViewSet(viewsets.ModelViewSet):
    queryset = Dokter.objects.all()
    serializer_class = DokterSerializer


class DiagnosaViewSet(viewsets.ModelViewSet):
    queryset = Diagnosa.objects.all()
    serializer_class = DiagnosaSerializer


class ObatViewSet(viewsets.ModelViewSet):
    queryset = Obat.objects.all()
    serializer_class = ObatSerializer


class PengobatanViewSet(viewsets.ModelViewSet):
    queryset = Pengobatan.objects.all()
    serializer_class = PengobatanSerializer

def home(request):
    return HttpResponse("""
    <h1>Selamat Datang</h1>
    <h2>REST API Pengobatan Pasien</h2>
    <p>username:Ilman</p>
    <p>password:ilman</p>
    <hr>
    <p>Silakan akses:</p>
    <ul>
        <li><a href="/admin/">Admin</a></li>
        <li><a href="/API/">REST API</a></li>
        <li><a href="/API/docs/">Document API</a></li>
        <li><a href="/API/schema/">API Schema</a></li>
    </ul>
    """)