from django.forms.models import model_to_dict
from parquenatural.models import Zone as ZoneModel

class Zones:

    def insert(self, d):
        z = ZoneModel()

        z.name = d.get('name')
        z.zone_type = d.get('zone_type')
        z.protection_level = d.get('protection_level')
        z.area = d.get('area')
        z.description = d.get('description')
        z.geom = d.get('geom')  # geometría en formato GEOSGeometry o WKT

        z.save()

        return {
            "ok": True,
            "message": "Zone inserted",
            "data": [model_to_dict(z)]
        }

    def update(self, d):
        id = d.get('id')

        try:
            z = ZoneModel.objects.get(id=id)
        except ZoneModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Zone {id} does not exist",
                "data": []
            }

        z.name = d.get('name', z.name)
        z.zone_type = d.get('zone_type', z.zone_type)
        z.protection_level = d.get('protection_level', z.protection_level)
        z.area = d.get('area', z.area)
        z.description = d.get('description', z.description)
        z.geom = d.get('geom', z.geom)

        z.save()

        return {
            "ok": True,
            "message": "Zone updated",
            "data": [{"rows_updated": 1}]
        }

    def delete(self, d):
        id = d.get('id')

        try:
            z = ZoneModel.objects.get(id=id)
        except ZoneModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Zone {id} does not exist",
                "data": []
            }

        z.delete()

        return {
            "ok": True,
            "message": "Zone deleted",
            "data": [{"rows_deleted": 1}]
        }

    def selectAsDicts(self, d):
        id = d.get('id')

        try:
            z = ZoneModel.objects.get(id=id)
        except ZoneModel.DoesNotExist:
            return {
                "ok": False,
                "message": f"Zone {id} does not exist",
                "data": []
            }

        data = model_to_dict(z)

        return {
            "ok": True,
            "message": "Zone retrieved",
            "data": [data]
        }

    def selectAllAsDicts(self):
        zones = ZoneModel.objects.all()
        data = [model_to_dict(z) for z in zones]

        return {
            "ok": True,
            "message": "Zones retrieved",
            "data": data
        }