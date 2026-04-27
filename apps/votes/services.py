from django.db import transaction
from .models import Vote

def cast_vote(user, candidate, election):

    with transaction.atomic():

        if user.has_voted:
            raise Exception("User already voted")

        if not election.is_active:
            raise Exception("Election not active")

        Vote.objects.create(
            user=user,
            candidate=candidate,
            election=election
        )

        user.has_voted = True
        user.save()