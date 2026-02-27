from utils.expeditor_data_generator import *

class PointPayloadBuilder:
    @staticmethod
    def point_create():
        return {
            "contacts": [
                {
                    "contact": None,
                    "email": None,
                    "extraPhone": None,
                    "extraSecondPhone": None,
                    "phone": None,
                    "secondPhone": None
                }
            ],
            "addressString": PointData.point_address(),
            "title": PointData.point_name(),
            "timezone": "Europe/Moscow",
            "status": PointData.point_status(),
            "latitude": None,
            "longitude": None,
            "addressType": PointData.point_type(),
            "loadingType": PointData.point_type(),
            "liftingCapacityMax": None,
            "maxHeightFromGroundInCm": PointData.max_height(),
            "comment": PointData.point_comment(),
            "pointOwnerInn": None,
            "vicinityRadius": None,
            "pointOwnerKpp": None,
            "externalId": None,
            "pointArrivalDuration": None,
            "pointDepartureDuration": None,
            "necessaryPass": 0,
            "statusFlowType": None,
            "cart": 0,
            "isFavorite": 0,
            "elevator": 0
        }