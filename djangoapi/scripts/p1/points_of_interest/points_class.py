import psycopg
from psycopg.rows import dict_row
from scripts.p1.myLib.connect import connect


class PointsOfInterest:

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

            name = data.get("name")
            type_ = data.get("type")
            description = data.get("description")
            altitude = data.get("altitude")
            accessibility = data.get("accessibility")
            geom = data.get("geom")
            if not geom:
                return self._response(False, "Geometry is required")

            # 1. Validar geometría
            cur.execute("""
                SELECT ST_IsValid(ST_GeomFromText(%s, 25830))
            """, (geom,))
            if not cur.fetchone()[0]:
                return self._response(False, "Invalid geometry")

            # 2. Validar que el punto está dentro de algún polígono (zone)
            cur.execute("""
                SELECT COUNT(*)
                FROM parque_natural.zones
                WHERE ST_Within(
                    ST_GeomFromText(%s, 25830),
                    geom
                )
            """, (geom,))

            if cur.fetchone()[0] == 0:
                return self._response(False, "Point is outside any zone")

            # 3. Insertar con redondeo
            cur.execute("""
                INSERT INTO parque_natural.points_of_interest
                (name, type, description, altitude, accessibility, geom)
                VALUES (%s, %s, %s, %s, %s,
                    ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001)
                )
                RETURNING id
            """, (name, type_, description, altitude, accessibility, geom))

            new_id = cur.fetchone()[0]
            conn.commit()

            return self._response(True, "Data inserted", [{"id": new_id}])

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn:
                conn.close()

    # ---------------------------
    # SELECT AS DICTS
    # ---------------------------
    def select_as_dicts(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            from psycopg.rows import dict_row 
            cur = conn.cursor(row_factory=dict_row)

            poi_id = data.get("id")

            cur.execute("""
                SELECT id, name, type, description, altitude, accessibility,
                       ST_AsText(geom) as geom
                FROM parque_natural.points_of_interest
                WHERE id = %s
            """, (poi_id,))

            rows = cur.fetchall()

            if not rows:
                return self._response(False, "No data found", None)

            return self._response(True, "Data retrieved", rows)

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn:
                conn.close()

    # ---------------------------
    # SELECT AS TUPLES
    # ---------------------------
    def select_as_tuples(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()

            poi_id = data.get("id")

            cur.execute("""
                SELECT id, name, type, description, altitude, accessibility, geom
                FROM parque_natural.points_of_interest
                WHERE id = %s
            """, (poi_id,))

            rows = cur.fetchall()

            if not rows:
                return self._response(False, "No data found", None)

            return self._response(True, "Data retrieved", rows)

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn:
                conn.close()

    # ---------------------------
    # DELETE
    # ---------------------------
    def delete(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()

            poi_id = data.get("id")

            cur.execute("""
                DELETE FROM parque_natural.points_of_interest
                WHERE id = %s
            """, (poi_id,))

            deleted = cur.rowcount
            conn.commit()

            return self._response(True, "Data deleted", [{"rows_deleted": deleted}])

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn:
                conn.close()

    # ---------------------------
    # UPDATE
    # ---------------------------
    def update(self, data: dict):
        conn = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()

            poi_id = data.get("id")
            name = data.get("name")
            type_ = data.get("type")
            description = data.get("description")
            altitude = data.get("altitude")
            accessibility = data.get("accessibility")
            geom = data.get("geom")

            if geom:
                # 1. Validar geometría
                cur.execute("""
                    SELECT ST_IsValid(ST_GeomFromText(%s, 25830))
                """, (geom,))
                if not cur.fetchone()[0]:
                    return self._response(False, "Invalid geometry")

                # 2. Validar que esté dentro de alguna zona
                cur.execute("""
                    SELECT COUNT(*)
                    FROM parque_natural.zones
                    WHERE ST_Within(
                        ST_GeomFromText(%s, 25830),
                        geom
                    )
                """, (geom,))

                if cur.fetchone()[0] == 0:
                    return self._response(False, "Point is outside any zone")

            # 3. Update
            cur.execute("""
                UPDATE parque_natural.points_of_interest
                SET name = COALESCE(%s, name),
                    type = COALESCE(%s, type),
                    description = COALESCE(%s, description),
                    altitude = COALESCE(%s, altitude),
                    accessibility = COALESCE(%s, accessibility),
                    geom = COALESCE(
                        ST_SnapToGrid(ST_GeomFromText(%s, 25830), 0.0001),
                        geom
                    )
                WHERE id = %s
            """, (name, type_, description, altitude, accessibility, geom, poi_id))

            updated = cur.rowcount
            conn.commit()

            return self._response(True, "Data updated", [{"rows_updated": updated}])

        except Exception as e:
            return self._response(False, str(e))
        finally:
            if conn:
                conn.close()