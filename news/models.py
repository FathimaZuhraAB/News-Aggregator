from django.db import models

class NewsArticle(models.Model):
    CATEGORY_CHOICES = [
        ('Politics', 'Politics'),
        ('Business', 'Business'),
        ('Sports', 'Sports'),
        ('Technology', 'Technology'),
        ('Entertainment', 'Entertainment'),
        ('Education', 'Education'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=500)
    link = models.URLField()
    source = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    published_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title