# pages/serializers.py
from rest_framework import serializers
from .models import Page, Block

class BlockSerializer(serializers.ModelSerializer):
    class Meta:
        model = Block
        fields = ['id', 'type', 'content', 'position', 'parent_block', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class PageSerializer(serializers.ModelSerializer):
    blocks = BlockSerializer(many=True, read_only=True)
    
    class Meta:
        model = Page
        fields = ['id', 'title', 'icon', 'cover_image', 'parent', 'blocks', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class PageListSerializer(serializers.ModelSerializer):
    """Simplified serializer for listing pages without blocks"""
    class Meta:
        model = Page
        fields = ['id', 'title', 'icon', 'cover_image', 'parent', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']