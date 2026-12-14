from typing import Optional

from fastapi import APIRouter

from moduels import BusRouteResponse
from repository import BusRouteRepository
from services import BusRouteService

router = APIRouter(prefix="/routes")
service = BusRouteService(repo=BusRouteRepository())

@router.get( "/rote_id",response_model=Optional[BusRouteResponse])
def get_by_id(route_id: int):
    return service.get_bus_route_by_id(route_id)