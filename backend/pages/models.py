# pages/models.py
from django.db import models
from django.conf import settings

class Page(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pages')
    title = models.CharField(max_length=255, default='Untitled')
    icon = models.CharField(max_length=50, blank=True, null=True)
    cover_image = models.URLField(blank=True, null=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='children')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class Block(models.Model):
    BLOCK_TYPES = [
        ('paragraph', 'Paragraph'),
        ('heading1', 'Heading 1'),
        ('heading2', 'Heading 2'),
        ('heading3', 'Heading 3'),
        ('bulleted_list', 'Bulleted List'),
        ('numbered_list', 'Numbered List'),
        ('todo', 'To-do'),
        ('quote', 'Quote'),
        ('code', 'Code'),
        ('divider', 'Divider'),
        ('image', 'Image'),
    ]
    
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='blocks')
    type = models.CharField(max_length=50, choices=BLOCK_TYPES, default='paragraph')
    content = models.JSONField(default=dict)
    position = models.PositiveIntegerField(default=0)
    parent_block = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='children')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['position']
    
    def __str__(self):
        return f"{self.type} - {self.page.title}"