from django.contrib.gis.geos import GEOSGeometry
import json
from django.http import JsonResponse
from django.forms.models import model_to_dict
from django.contrib.gis.geos import Point

from core.myLib.baseDjangoView import BaseDjangoView

from .models import Zone, Trail, PointOfInterest


# =========================================================
# ZONES
# =========================================================

class ZonasView(BaseDjangoView):

    def insert(self, request, *args, **kwargs):

        d = request.POST

        try:
            geom = GEOSGeometry(d.get("geom"), srid=25830)

            if not geom.valid:
                return JsonResponse({
                    "ok": False,
                    "message": "Invalid polygon geometry",
                    "data": []
                })

            geom = geom.simplify(0.0001, preserve_topology=True)

            if Zone.objects.filter(geom__intersects=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Polygon intersects another polygon",
                    "data": []
                })

            z = Zone.objects.create(
                name=d.get("name"),
                zone_type=d.get("zone_type"),
                protection_level=d.get("protection_level"),
                area=d.get("area"),
                description=d.get("description"),
                geom=geom
            )

            return JsonResponse({
                "ok": True,
                "message": "Zone inserted",
                "data": [{"id": z.id}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": str(e),
                "data": []
            })


    def update(self, request, *args, **kwargs):

        d = request.POST
        id = d.get("id")

        try:

            geom = GEOSGeometry(d.get("geom"), srid=25830)

            if not geom.valid:
                return JsonResponse({
                    "ok": False,
                    "message": "Invalid polygon geometry",
                    "data": []
                })

            geom = geom.simplify(0.0001, preserve_topology=True)

            if Zone.objects.exclude(id=id).filter(geom__intersects=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Polygon intersects another polygon",
                    "data": []
                })

            rows = Zone.objects.filter(id=id).update(
                name=d.get("name"),
                zone_type=d.get("zone_type"),
                protection_level=d.get("protection_level"),
                area=d.get("area"),
                description=d.get("description"),
                geom=geom
            )

            return JsonResponse({
                "ok": True,
                "message": "Zone updated",
                "data": [{"rows_updated": rows}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": str(e),
                "data": []
            })


    def delete(self, id):
        rows, _ = Zone.objects.filter(id=id).delete()
        return JsonResponse({
            "ok": True,
            "message": "Zone deleted" if rows > 0 else "Zone not found",
            "data": [{"rows_deleted": rows}]
    })


    def selectone(self, id):

        z = Zone.objects.filter(id=id).first()

        if not z:
            return JsonResponse({
                "ok": False,
                "message": "Zone not found",
                "data": []
            })

        d = model_to_dict(z)
        d["geom"] = z.geom.wkt

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": [d]
        })


    def selectall(self):

        data = []

        for z in Zone.objects.all():

            d = model_to_dict(z)
            d["geom"] = z.geom.wkt if z.geom else None

            data.append(d)

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": data
        })


# =========================================================
# TRAILS
# =========================================================

class TrailsView(BaseDjangoView):

    def insert(self, request, *args, **kwargs):

        d = request.POST

        try:

            geom = GEOSGeometry(d.get("geom"), srid=25830)

            if not geom.valid:
                return JsonResponse({
                    "ok": False,
                    "message": "Invalid linestring geometry",
                    "data": []
                })

            geom = geom.simplify(0.0001, preserve_topology=True)

            # COMPROBAR INTERSECCIONES
            if Trail.objects.filter(geom__intersects=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Line intersects another line",
                    "data": []
                })

            t = Trail.objects.create(
                name=d.get("name"),
                difficulty=d.get("difficulty"),
                length_km=d.get("length_km"),
                estimated_time=d.get("estimated_time"),
                surface_type=d.get("surface_type"),
                geom=geom
            )

            return JsonResponse({
                "ok": True,
                "message": "Trail inserted",
                "data": [{"id": t.id}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": str(e),
                "data": []
            })


    def update(self, request, *args, **kwargs):

        d = request.POST
        id = d.get("id")

        try:

            geom = GEOSGeometry(d.get("geom"), srid=25830)

            if not geom.valid:
                return JsonResponse({
                    "ok": False,
                    "message": "Invalid linestring geometry",
                    "data": []
                })

            geom = geom.simplify(0.0001, preserve_topology=True)

            if Trail.objects.exclude(id=id).filter(geom__intersects=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Line intersects another line",
                    "data": []
                })

            rows = Trail.objects.filter(id=id).update(
                name=d.get("name"),
                difficulty=d.get("difficulty"),
                length_km=d.get("length_km"),
                estimated_time=d.get("estimated_time"),
                surface_type=d.get("surface_type"),
                geom=geom
            )

            return JsonResponse({
                "ok": True,
                "message": "Trail updated",
                "data": [{"rows_updated": rows}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": str(e),
                "data": []
            })


    def delete(self, id):
        rows, _ = Trail.objects.filter(id=id).delete()
        return JsonResponse({
            "ok": True,
            "message": "Trail deleted",
            "data": [{"rows_deleted": rows}]
    })


    def selectone(self, id):

        t = Trail.objects.filter(id=id).first()

        if not t:
            return JsonResponse({
                "ok": False,
                "message": "Trail not found",
                "data": []
            })

        d = model_to_dict(t)
        d["geom"] = t.geom.wkt

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": [d]
        })


    def selectall(self):

        data = []

        for t in Trail.objects.all():

            d = model_to_dict(t)
            d["geom"] = t.geom.wkt

            data.append(d)

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": data
        })


# =========================================================
# POINTS OF INTEREST
# =========================================================

class PointsOfInterestView(BaseDjangoView):

    def insert(self, request, *args, **kwargs):

        d = request.POST

        try:

            geom = GEOSGeometry(d.get("geom"), srid=25830)

            if not geom.valid:
                return JsonResponse({
                    "ok": False,
                    "message": "Invalid point geometry",
                    "data": []
                })

            geom = geom.simplify(0.0001, preserve_topology=True)

            # EL PUNTO DEBE ESTAR DENTRO DE ALGÚN POLÍGONO
            if not Zone.objects.filter(geom__contains=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Point outside polygon zones",
                    "data": []
                })

            p = PointOfInterest.objects.create(
                name=d.get("name"),
                type=d.get("type"),
                description=d.get("description"),
                altitude=d.get("altitude"),
                accessibility=d.get("accessibility"),
                geom=geom
            )

            return JsonResponse({
                "ok": True,
                "message": "Point inserted",
                "data": [{"id": p.id}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": str(e),
                "data": []
            })

    def update(self, request, id):
        d = request.POST
        
        try:
            geom_wkt = d.get("geom")
            if not geom_wkt:
                return JsonResponse({
                    "ok": False,
                    "message": "La geometría (geom) es obligatoria",
                    "data": []
                })
            
            # Forzamos el SRID al sistema que usáis en clase (UTM 30N)
            geom = GEOSGeometry(geom_wkt, srid=25830)
            
            # Validación espacial idéntica al insert
            if not Zone.objects.filter(geom__contains=geom).exists():
                return JsonResponse({
                    "ok": False,
                    "message": "Point outside polygon zones",
                    "data": []
                })

            # 3. Buscamos el punto por ID
            point = PointOfInterest.objects.filter(id=id).first()

            if not point:
                return JsonResponse({
                    "ok": False,
                    "message": "Point not found",
                    "data": []
                })

            # 4. Asignamos los datos reales usando .get()
            point.name = d.get("name")
            point.type = d.get("type")
            point.description = d.get("description")
            
            # Validación de altitud: si viene vacío, no guardamos cadena vacía en campo numérico
            altitude_val = d.get("altitude")
            point.altitude = altitude_val if altitude_val and altitude_val != '' else None
            
            point.accessibility = d.get("accessibility")
            point.geom = geom
        
            # 5. Guardamos en PostGIS
            point.save()

            return JsonResponse({
                "ok": True,
                "message": "Point updated correctly",
                "data": [{"id": point.id}]
            })

        except Exception as e:
            return JsonResponse({
                "ok": False,
                "message": f"Error en la base de datos: {str(e)}",
                "data": []
            })



    def delete(self, id):
        rows, _ = PointOfInterest.objects.filter(id=id).delete()
        return JsonResponse({
            "ok": True,
            "message": "Point deleted",
            "data": [{"rows_deleted": rows}]
    })


    def selectone(self, id):

        p = PointOfInterest.objects.filter(id=id).first()

        if not p:
            return JsonResponse({
                "ok": False,
                "message": "Point not found",
                "data": []
            })

        d = model_to_dict(p)
        d["geom"] = p.geom.wkt

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": [d]
        })


    def selectall(self):

        data = []

        for p in PointOfInterest.objects.all():

            d = model_to_dict(p)
            d["geom"] = p.geom.wkt

            data.append(d)

        return JsonResponse({
            "ok": True,
            "message": "Data retrieved",
            "data": data
        })