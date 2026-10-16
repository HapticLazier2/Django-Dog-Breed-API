from rest_framework.routers import DefaultRouter

from . import controllers


class OptionalSlashRouter(DefaultRouter):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.trailing_slash = "/?"


router = OptionalSlashRouter()
router.register(r"dogs", controllers.DogViewSet, basename="dog")
router.register(r"breeds", controllers.BreedViewSet, basename="breed")

urlpatterns = router.urls