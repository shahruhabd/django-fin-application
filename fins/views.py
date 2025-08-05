from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import FinancialOrganization
from .serializers import FinancialOrganizationSerializer

class BanksView(APIView):
    """
    Список банков
    """

    def get(self, request):
        banks = FinancialOrganization.objects.filter(org_type='bank')
        serializer = FinancialOrganizationSerializer(banks, many=True)
        return Response(serializer.data)