from django.db import models

class IssueReport(models.Model):

    CATEGORY_CHOICES = [
        ('water',        'Water Leak'),
        ('electricity',  'Electricity Fault'),
        ('road',         'Road / Pothole'),
        ('waste',        'Waste Collection'),
    ]

    STATUS_CHOICES = [
        ('pending',      'Pending'),
        ('acknowledged', 'Acknowledged'),
        ('in_progress',  'In Progress'),
        ('resolved',     'Resolved'),
    ]

    category     = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    location     = models.CharField(max_length=255)
    description  = models.TextField(blank=True, null=True)
    photo        = models.ImageField(upload_to='issue_photos/', blank=True, null=True)
    phone        = models.CharField(max_length=15, blank=True, null=True)
    status       = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    submitted_at = models.DateTimeField(auto_now_add=True)
    reference    = models.CharField(max_length=10, unique=True, blank=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.reference:
            self.reference = f"REF-{self.pk:05d}"
            super().save(update_fields=['reference'])

    def __str__(self):
        return f"{self.reference} | {self.get_category_display()} | {self.status}"