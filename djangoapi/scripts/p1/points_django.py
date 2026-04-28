from django.forms.models import model_to_dict
from parquenatural.models import PointOfInterest as PointModel

class Points:

    def insert(self, d):
        p = PointModel()

        p.name = d.get('name')
        p.type = d.get('type')
        p.description = d.get('description')
        p.altitude = d.get('altitude')
        p.accessibility = d.get('accessibility')
        p.geom = d.get('geom')  # Point (WKT o GEOSGeometry)

        p.save()

        return {
            "ok": True,
            "message": "Point inserted",
            "data": [model_to_dict(p)]
        }

    def update(self, d):
        id = d.get('id')

        try:
            p = PointModel.objects.get(id=id)
        except PointModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Point {id} does not exist",
                "data": []
            }

        p.name = d.get('name', p.name)
        p.type = d.get('type', p.type)
        p.description = d.get('description', p.description)
        p.altitude = d.get('altitude', p.altitude)
        p.accessibility = d.get('accessibility', p.accessibility)
        p.geom = d.get('geom', p.geom)

        p.save()

        return {
            "ok": True,
            "message": "Point updated",
            "data": [{"rows_updated": 1}]
        }

    def delete(self, d):
        id = d.get('id')

        try:
            p = PointModel.objects.get(id=id)
        except PointModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Point {id} does not exist",
                "data": []
            }

        p.delete()

        return {
            "ok": True,
            "message": "Point deleted",
            "data": [{"rows_deleted": 1}]
        }

    def selectAsDicts(self, d):
        id = d.get('id')

        try:
            p = PointModel.objects.get(id=id)
        except PointModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Point {id} does not exist",
                "data": []
            }

        return {
            "ok": True,
            "message": "Point retrieved",
            "data": [model_to_dict(p)]
        }

    def selectAllAsDicts(self):
        points = PointModel.objects.all()
        data = [model_to_dict(p) for p in points]

        return {
            "ok": True,
            "message": "Points retrieved",
            "data": data
        }