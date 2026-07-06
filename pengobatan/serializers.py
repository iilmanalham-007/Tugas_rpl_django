from rest_framework import serializers
from .models import Pasien, Dokter, Diagnosa, Obat, Pengobatan


class PasienSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pasien
        fields = '__all__'


class DokterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dokter
        fields = '__all__'


class DiagnosaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diagnosa
        fields = '__all__'


class ObatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Obat
        fields = '__all__'


class PengobatanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengobatan
        fields = '__all__'