from django.forms.models import model_to_dict
from parquenatural.models import Trail as TrailModel

class Trails:

    def insert(self, d):
        t = TrailModel()

        t.name = d.get('name')
        t.difficulty = d.get('difficulty')
        t.length_km = d.get('length_km')
        t.estimated_time = d.get('estimated_time')
        t.surface_type = d.get('surface_type')
        t.geom = d.get('geom')  # LineString (WKT o GEOSGeometry)

        t.save()

        return {
            "ok": True,
            "message": "Trail inserted",
            "data": [model_to_dict(t)]
        }

    def update(self, d):
        id = d.get('id')

        try:
            t = TrailModel.objects.get(id=id)
        except TrailModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Trail {id} does not exist",
                "data": []
            }

        t.name = d.get('name', t.name)
        t.difficulty = d.get('difficulty', t.difficulty)
        t.length_km = d.get('length_km', t.length_km)
        t.estimated_time = d.get('estimated_time', t.estimated_time)
        t.surface_type = d.get('surface_type', t.surface_type)
        t.geom = d.get('geom', t.geom)

        t.save()

        return {
            "ok": True,
            "message": "Trail updated",
            "data": [{"rows_updated": 1}]
        }

    def delete(self, d):
        id = d.get('id')

        try:
            t = TrailModel.objects.get(id=id)
        except TrailModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Trail {id} does not exist",
                "data": []
            }

        t.delete()

        return {
            "ok": True,
            "message": "Trail deleted",
            "data": [{"rows_deleted": 1}]
        }

    def selectAsDicts(self, d):
        id = d.get('id')

        try:
            t = TrailModel.objects.get(id=id)
        except TrailModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Trail {id} does not exist",
                "data": []
            }

        return {
            "ok": True,
            "message": "Trail retrieved",
            "data": [model_to_dict(t)]
        }

    def selectAllAsDicts(self):
        trails = TrailModel.objects.all()
        data = [model_to_dict(t) for t in trails]

        return {
            "ok": True,
            "message": "Trails retrieved",
            "data": data
        }