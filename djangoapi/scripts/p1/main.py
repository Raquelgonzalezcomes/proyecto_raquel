import sys
import json

# Imports corregidos según tus nombres de archivos
from scripts.p1.zones.class_zones import Zones
from scripts.p1.trails.trails_class import Trails
from scripts.p1.points_of_interest.points_class import PointsOfInterest


def main():
    if len(sys.argv) < 4:
        print("Usage: python main.py <table> <operation> '<json_data>'")
        return

    table = sys.argv[1]
    operation = sys.argv[2]
    data = json.loads(sys.argv[3])

    # ---------------------------
    # ZONES
    # ---------------------------
    if table == "zones":
        obj = Zones()

        if operation == "insert":
            result = obj.insert(data)
        elif operation == "select":
            result = obj.select_as_dicts(data)
        elif operation == "select_tuples":
            result = obj.select_as_tuples(data)
        elif operation == "update":
            result = obj.update(data)
        elif operation == "delete":
            result = obj.delete(data)
        else:
            result = {"ok": False, "message": "Invalid operation", "data": None}

    # ---------------------------
    # TRAILS
    # ---------------------------
    elif table == "trails":
        obj = Trails()

        if operation == "insert":
            result = obj.insert(data)
        elif operation == "select":
            result = obj.select_as_dicts(data)
        elif operation == "select_tuples":
            result = obj.select_as_tuples(data)
        elif operation == "update":
            result = obj.update(data)
        elif operation == "delete":
            result = obj.delete(data)
        else:
            result = {"ok": False, "message": "Invalid operation", "data": None}

    # ---------------------------
    # POINTS OF INTEREST
    # ---------------------------
    elif table == "points_of_interest":
        obj = PointsOfInterest()

        if operation == "insert":
            result = obj.insert(data)
        elif operation == "select":
            result = obj.select_as_dicts(data)
        elif operation == "select_tuples":
            result = obj.select_as_tuples(data)
        elif operation == "update":
            result = obj.update(data)
        elif operation == "delete":
            result = obj.delete(data)
        else:
            result = {"ok": False, "message": "Invalid operation", "data": None}

    else:
        result = {"ok": False, "message": "Invalid table", "data": None}

    print(result)


if __name__ == "__main__":
    main()