from rest_framework.views import APIView
from rest_framework.response import Response
from .services import cast_vote
from apps.elections.models import Candidate, Election

class VoteView(APIView):

    def post(self, request):
        user = request.user
        candidate_id = request.data['candidate_id']
        election_id = request.data['election_id']

        candidate = Candidate.objects.get(id=candidate_id)
        election = Election.objects.get(id=election_id)

        cast_vote(user, candidate, election)

        return Response({"message": "Vote enregistree"})


class ResultView(APIView):

    def get(self, request):
        results = Candidate.objects.annotate(
            total_votes=Count('vote')
        )

        data = [
            {
                "candidate": r.name,
                "votes": r.total_votes
            }
            for r in results
        ]

        return Response(data)