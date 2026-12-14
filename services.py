from starlette import status
from starlette.exceptions import HTTPException
from typing import Optional

from moduels import BusRouteResponse
from repository import BusRouteRepository


class BusRouteService:

    def __init__(self,repo: BusRouteRepository):
        self.repo = repo

    def get_bus_route_by_id(self,route_id) -> Optional[BusRouteResponse]:
        route = self.repo.get_by_id(route_id)

        if not route:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail='bus route not found')

        return route