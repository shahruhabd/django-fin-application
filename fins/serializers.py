from .models import FinancialOrganization
from rest_framework import serializers

class FinancialOrganizationSerializer(serializers.ModelSerializer):
    logo = serializers.ImageField(use_url=True)
    class Meta:
        model = FinancialOrganization
        fields = '__all__'