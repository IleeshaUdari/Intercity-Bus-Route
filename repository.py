from typing import Optional

from psycopg2._psycopg import cursor
from psycopg2.extras import RealDictCursor

from database import get_db_connection
from moduels import BusRouteResponse


class BusRouteRepository:
    def get_by_id(self,route_id) -> Optional[BusRouteResponse]:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute("""SELECT * FROM bus_route
                        WHERE id = "%s;" """,(route_id,))
        route = cursor.fetchone()

        cursor.close()
        conn.close()

        return BusRouteResponse(**route) if route else None
    