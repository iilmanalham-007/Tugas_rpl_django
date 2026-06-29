from django.db import models

class Pasien(models.Model):
    id_pasien = models.AutoField(primary_key=True)
    nama_pasien = models.CharField(max_length=100)
    jenis_kelamin = models.CharField(max_length=20)
    tanggal_lahir = models.DateField()
    alamat = models.TextField()

    class Meta:
        verbose_name = "Pasien"
        verbose_name_plural = "Pasien"

    def __str__(self):
        return self.nama_pasien


class Dokter(models.Model):
    id_dokter = models.AutoField(primary_key=True)
    nama_dokter = models.CharField(max_length=100)
    spesialis = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Dokter"
        verbose_name_plural = "Dokter"

    def __str__(self):
        return self.nama_dokter


class Diagnosa(models.Model):
    id_diagnosa = models.AutoField(primary_key=True)
    nama_diagnosa = models.CharField(max_length=100)
    keterangan = models.TextField()

    class Meta:
        verbose_name = "Diagnosa"
        verbose_name_plural = "Diagnosa"

    def __str__(self):
        return self.nama_diagnosa


class Obat(models.Model):
    id_obat = models.AutoField(primary_key=True)
    nama_obat = models.CharField(max_length=100)
    dosis = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Obat"
        verbose_name_plural = "Obat"

    def __str__(self):
        return self.nama_obat


class Pengobatan(models.Model):
    id_pengobatan = models.AutoField(primary_key=True)
    pasien = models.ForeignKey(Pasien, on_delete=models.CASCADE)
    dokter = models.ForeignKey(Dokter, on_delete=models.CASCADE)
    diagnosa = models.ForeignKey(Diagnosa, on_delete=models.CASCADE)
    obat = models.ForeignKey(Obat, on_delete=models.CASCADE)
    tanggal_pengobatan = models.DateField()
    catatan = models.TextField()

    class Meta:
        verbose_name = "Pengobatan"
        verbose_name_plural = "Pengobatan"

    def __str__(self):
        return f"Pengobatan {self.id_pengobatan}"