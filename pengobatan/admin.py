from django.contrib import admin
from .models import Pasien, Dokter, Diagnosa, Obat, Pengobatan

admin.site.register(Pasien)
admin.site.register(Dokter)
admin.site.register(Diagnosa)
admin.site.register(Obat)
admin.site.register(Pengobatan)
