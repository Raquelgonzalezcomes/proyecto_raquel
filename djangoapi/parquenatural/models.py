from django.contrib.gis.db import models

class Zone(models.Model):
    name = models.CharField(max_length=100)
    zone_type = models.CharField(max_length=50)
    protection_level = models.CharField(max_length=50)
    area = models.DecimalField(max_digits=15, decimal_places=2)
    description = models.TextField()
    geom = models.PolygonField(srid=25830)

    class Meta:
        managed = False # Muy importante: Django no intentará crearla
        db_table = 'parque_natural"."zones' # Esquema y tabla reales

class Trail(models.Model):
    name = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=50)
    length_km = models.DecimalField(max_digits=10, decimal_places=2)
    estimated_time = models.CharField(max_length=50)
    surface_type = models.CharField(max_length=50)
    geom = models.LineStringField(srid=25830)

    class Meta:
        managed = False
        db_table = 'parque_natural"."trails'

class PointOfInterest(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    description = models.TextField()
    altitude = models.DecimalField(max_digits=10, decimal_places=2)
    accessibility = models.CharField(max_length=50)
    geom = models.PointField(srid=25830)

    class Meta:
        managed = False
        db_table = 'parque_natural"."points_of_interest'