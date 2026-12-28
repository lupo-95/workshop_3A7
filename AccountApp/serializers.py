from rest_framework import serializers

from AccountApp.models import Doctor, Specialty


    
class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model=Specialty
        fields='__all__'
        read_only_fields=['created_at','updated_at']


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Doctor
        fields='__all__'
        read_only_fields=['created_at','updated_at']