from rest_framework import serializers
from .models import Project


class projectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'title', 'description', 'technology', 'create_date')
        read_only_fields = ('create_date', )
