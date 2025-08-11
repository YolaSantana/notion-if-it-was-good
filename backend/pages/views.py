# pages/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Page, Block
from .serializers import PageSerializer, PageListSerializer, BlockSerializer

class PageViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Page.objects.filter(user=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PageListSerializer
        return PageSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        """Get a specific page with all its blocks"""
        page = self.get_object()
        serializer = PageSerializer(page)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_block(self, request, pk=None):
        """Add a block to a specific page"""
        page = self.get_object()
        serializer = BlockSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(page=page)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BlockViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = BlockSerializer
    
    def get_queryset(self):
        # Only return blocks from pages owned by the current user
        return Block.objects.filter(page__user=self.request.user)
    
    def perform_create(self, serializer):
        # Ensure the page belongs to the current user
        page_id = self.request.data.get('page')
        if page_id:
            page = get_object_or_404(Page, id=page_id, user=self.request.user)
            serializer.save(page=page)
        else:
            # If no page specified, use the page from the URL if available
            serializer.save()
    
    def update(self, request, *args, **kwargs):
        """Update a block"""
        block = self.get_object()
        # Verify the block belongs to a page owned by the user
        if block.page.user != request.user:
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete a block"""
        block = self.get_object()
        # Verify the block belongs to a page owned by the user
        if block.page.user != request.user:
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        return super().destroy(request, *args, **kwargs)