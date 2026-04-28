import psycopg
from psycopg.rows import dict_row
from scripts.p1.myLib.connect import connect

class Trails:

    # ---------------------------
    # UTIL: respuesta estándar
    # ---------------------------
    def _response(self, ok, message, data=None):
        return {
            "ok": ok,
            "message": message,
            "data": data
        }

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

            # Extraemos TUS columnas reales de la imagen
            name = data.get("name")
            difficulty = data.get("difficulty")
            length_km = data.get("length_km")
            estimated_time = data.get("estimated_time")
            surface_type = data.get("surface_type")
            geom = data.get("geom")  # WKT LINESTRING

            if not geom:
                return self._response(False, "Geometry is required")

            # 1. Validar geometría
            cur.execute("SELECT ST_IsValid(ST_GeomFromText(%s, 25830))", (geom,))
            if not cur.fetchone()[0]:
                return self._response(False, "Invalid geometry")

            # 2. Validar que no intersecta con otras líneas
            cur.execute("""
                SELECT COUNT(*)
                FROM parque_natural.trails
                WHERE ST_Intersects(geom, ST_GeomFromText(%s, 25830))
            """, (geom,))

            if cur.fetchone()[0] > 0:
                return self._response(False, "Geometry intersects with an existing trail")

            # 3. Insertar con TUS columnas y redondeo
            cur.execute("""
                INSERT INTO parque_natural.trails 
                (name, difficulty, length_km, estimated_time, surface_type, geom)
                VALUES (%s, %s, %s, %s, %s,
                    ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001)
                )
                RETURNING id
            """, (name, difficulty, length_km, estimated_time, surface_type, geom))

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

            trail_id = data.get("id")

            # Seleccionamos TUS columnas reales
            cur.execute("""
                SELECT id, name, difficulty, length_km, estimated_time, surface_type,
                       ST_AsText(geom) as geom
                FROM parque_natural.trails
                WHERE id = %s
            """, (trail_id,))

            rows = cur.fetchall()
            if not rows:
                return self._response(False, "No data found", None)

            return self._response(True, "Data retrieved", rows)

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
            trail_id = data.get("id")
            cur.execute("DELETE FROM parque_natural.trails WHERE id = %s", (trail_id,))
            deleted = cur.rowcount
            conn.commit()
            return self._response(True, "Data deleted", [{"rows_deleted": deleted}])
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

            trail_id = data.get("id")
            name = data.get("name")
            difficulty = data.get("difficulty")
            length_km = data.get("length_km")
            estimated_time = data.get("estimated_time")
            surface_type = data.get("surface_type")
            geom = data.get("geom")

            if geom:
                # 1. Validar geometría
                cur.execute("SELECT ST_IsValid(ST_GeomFromText(%s, 25830))", (geom,))
                if not cur.fetchone()[0]:
                    return self._response(False, "Invalid geometry")

                # 2. Validar intersección
                cur.execute("""
                    SELECT COUNT(*)
                    FROM parque_natural.trails
                    WHERE id <> %s AND ST_Intersects(geom, ST_GeomFromText(%s, 25830))
                """, (trail_id, geom))
                if cur.fetchone()[0] > 0:
                    return self._response(False, "Geometry intersects with an existing trail")

            # 3. Update con TUS columnas
            cur.execute("""
                UPDATE parque_natural.trails
                SET name = COALESCE(%s, name),
                    difficulty = COALESCE(%s, difficulty),
                    length_km = COALESCE(%s, length_km),
                    estimated_time = COALESCE(%s, estimated_time),
                    surface_type = COALESCE(%s, surface_type),
                    geom = COALESCE(ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001), geom)
                WHERE id = %s
            """, (name, difficulty, length_km, estimated_time, surface_type, geom, trail_id))

            updated = cur.rowcount
            conn.commit()
            return self._response(True, "Data updated", [{"rows_updated": updated}])
        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn: conn.close()