import os
import django
import sys

# Configuración de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoapi.settings')
django.setup()

# Imports de tus clases (Asegúrate de que los nombres de archivo y clase coincidan)
from scripts.p1.zones_django import Zones
from scripts.p1.trails_django import Trails
from scripts.p1.points_django import Points # O 'Points', como lo hayas llamado

def run():
    print("--- INICIANDO TEST COMPLETO DJANGO ORM ---")
    
    # 1. Test Trails
    t = Trails()
    
    print("\n[TRAIL] Probando flujo completo...")
    # INSERT (He quitado los "..." y puesto datos reales)
    res_ins = t.insert({
        'name': 'Senda de Prueba', 
        'difficulty': 'Baja', 
        'length_km': 5.5, 
        'estimated_time': '2h', 
        'surface_type': 'Tierra', 
        'geom': 'LINESTRING(0 0, 5 5)'
    })
    
    if res_ins['ok']:
        new_id = res_ins['data'][0]['id']
        print(f"-> Insertado correctamente con ID: {new_id}")
        
        # 2. SELECT
        print("-> Prueba Select:", t.selectAsDicts({'id': new_id}))
        
        # 3. UPDATE
        print("-> Prueba Update:", t.update({'id': new_id, 'name': 'Senda Nombre Editado'}))
        
        # 4. DELETE (Opcional, descoméntalo si quieres borrarlo al terminar)
        # print("-> Prueba Delete:", t.delete({'id': new_id}))
    else:
        print("Error en el insert:", res_ins['message'])

if __name__ == "__main__":
    run()
    
# 2. Test Zones
    z = Zones()
    print("\n[ZONE] Probando flujo completo...")
    res_z = z.insert({
        'name': 'Zona de Test', 'zone_type': 'Reserva', 
        'protection_level': 'Alta', 'area': 150.0, 
        'description': 'Test final', 'geom': 'POLYGON((0 0, 0 1, 1 1, 1 0, 0 0))'
    })
    if res_z['ok']:
        z_id = res_z['data'][0]['id']
        print(f"-> Insertada Zona ID: {z_id}")
        print("-> Prueba Update:", z.update({'id': z_id, 'name': 'Zona Actualizada'}))

    # 3. Test Points
    p = Points() # Ajusta a PointsOfInterest si ese es el nombre de tu clase
    print("\n[POI] Probando flujo completo...")
    res_p = p.insert({
        'name': 'Punto Test', 'type': 'Mirador', 
        'description': 'Vista', 'altitude': 100, 
        'accessibility': 'Si', 'geom': 'POINT(1 1)'
    })
    if res_p['ok']:
        p_id = res_p['data'][0]['id']
        print(f"-> Insertado Punto ID: {p_id}")
        print("-> Prueba Select:", p.selectAsDicts({'id': p_id}))

    print("\n--- TEST FINALIZADO CON ÉXITO ---")