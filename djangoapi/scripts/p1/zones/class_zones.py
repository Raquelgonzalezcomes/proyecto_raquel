import psycopg
from psycopg.rows import dict_row
from scripts.p1.myLib.connect import connect

class Zones:

    def _response(self, ok, message, data=None):
        return {"ok": ok, "message": message, "data": data}

    def _get_conn(self):
        return connect()

    # ---------------------------
    # INSERT
    # ---------------------------
    def insert(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()

            # Extraemos TUS columnas reales
            name = data.get("name")
            zone_type = data.get("zone_type")
            protection_level = data.get("protection_level")
            area = data.get("area")
            description = data.get("description")
            geom = data.get("geom")

            if not geom:
                return self._response(False, "Geometry is required")

            # 1. Validar geometría
            cur.execute("SELECT ST_IsValid(ST_GeomFromText(%s, 25830))", (geom,))
            if not cur.fetchone()[0]:
                return self._response(False, "Invalid geometry")

            # 2. Validar solapamiento (Requisito 4.9.2)
            # Usamos ST_Overlaps para asegurar que no se encabalguen áreas
            cur.execute("""
                SELECT COUNT(*)
                FROM parque_natural.zones
                WHERE ST_Overlaps(geom, ST_GeomFromText(%s, 25830))
                OR ST_Within(ST_GeomFromText(%s, 25830), geom)
            """, (geom, geom))

            if cur.fetchone()[0] > 0:
                return self._response(False, "Geometry overlaps with an existing zone")

            # 3. Insertar con redondeo a 0.0001
            cur.execute("""
                INSERT INTO parque_natural.zones 
                (name, zone_type, protection_level, area, description, geom)
                VALUES (%s, %s, %s, %s, %s,
                    ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001)
                )
                RETURNING id
            """, (name, zone_type, protection_level, area, description, geom))

            new_id = cur.fetchone()[0]
            conn.commit()
            return self._response(True, "Data inserted", [{"id": new_id}])

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn: conn.close()

    # ---------------------------
    # SELECT AS DICTS
    # ---------------------------
    def select_as_dicts(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor(row_factory=dict_row)
            zone_id = data.get("id")

            cur.execute("""
                SELECT id, name, zone_type, protection_level, area, description, 
                       ST_AsText(geom) as geom
                FROM parque_natural.zones
                WHERE id = %s
            """, (zone_id,))

            rows = cur.fetchall()
            if not rows:
                return self._response(False, "No data found", None)

            return self._response(True, "Data retrieved", rows)
        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn: conn.close()

    # ---------------------------
    # UPDATE
    # ---------------------------
    def update(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()

            zone_id = data.get("id")
            name = data.get("name")
            zone_type = data.get("zone_type")
            protection_level = data.get("protection_level")
            area = data.get("area")
            description = data.get("description")
            geom = data.get("geom")

            if geom:
                # Validar solapamiento excluyendo la propia zona
                cur.execute("""
                    SELECT COUNT(*)
                    FROM parque_natural.zones
                    WHERE id <> %s
                    AND (ST_Overlaps(geom, ST_GeomFromText(%s, 25830))
                         OR ST_Within(ST_GeomFromText(%s, 25830), geom))
                """, (zone_id, geom, geom))
                if cur.fetchone()[0] > 0:
                    return self._response(False, "Geometry overlaps with an existing zone")

            cur.execute("""
                UPDATE parque_natural.zones
                SET name = COALESCE(%s, name),
                    zone_type = COALESCE(%s, zone_type),
                    protection_level = COALESCE(%s, protection_level),
                    area = COALESCE(%s, area),
                    description = COALESCE(%s, description),
                    geom = COALESCE(ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001), geom)
                WHERE id = %s
            """, (name, zone_type, protection_level, area, description, geom, zone_id))

            updated = cur.rowcount
            conn.commit()
            return self._response(True, "Data updated", [{"rows_updated": updated}])
        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn: conn.close()

    # ---------------------------
    # DELETE
    # ---------------------------
    def delete(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()
            zone_id = data.get("id")
            cur.execute("DELETE FROM parque_natural.zones WHERE id = %s", (zone_id,))
            deleted = cur.rowcount
            conn.commit()
            return self._response(True, "Data deleted", [{"rows_deleted": deleted}])
        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn: conn.close()