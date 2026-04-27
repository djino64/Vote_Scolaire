from rest_framework.viewsets import ModelViewSet
from .models import Election, Candidate
from .serializers import ElectionSerializer, CandidateSerializer

class ElectionViewSet(ModelViewSet):
    queryset = Election.objects.all()
    serializer_class = ElectionSerializer


class CandidateViewSet(ModelViewSet):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer