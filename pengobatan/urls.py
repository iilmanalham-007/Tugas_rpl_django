from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    PasienViewSet,
    DokterViewSet,
    DiagnosaViewSet,
    ObatViewSet,
    PengobatanViewSet,
)

router = DefaultRouter()

router.register(r'pasien', PasienViewSet)
router.register(r'dokter', DokterViewSet)
router.register(r'diagnosa', DiagnosaViewSet)
router.register(r'obat', ObatViewSet)
router.register(r'pengobatan', PengobatanViewSet)

urlpatterns = [
    path('', include(router.urls)),
]