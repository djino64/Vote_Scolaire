from rest_framework.routers import DefaultRouter
from .views import ElectionViewSet, CandidateViewSet

router = DefaultRouter()
router.register('elections', ElectionViewSet)
router.register('candidates', CandidateViewSet)

urlpatterns = router.urls