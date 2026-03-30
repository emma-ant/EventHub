from django.db import models
import uuid

class EventStatus(models.TextChoices):
    DRAFT = 'DRAFT', 'Draft'
    PUBLISHED = 'PUBLISHED', 'Published'
    CANCELLED = 'CANCELLED', 'Cancelled'

class Event(models.Model):
    # Attributes
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    capacity = models.IntegerField()
    status = models.CharField(
        max_length=10,
        choices=EventStatus.choices,
        default=EventStatus.DRAFT
    )

    
    # a club organizes 0 to many events
    club = models.ForeignKey(
        'Club', 
        on_delete=models.CASCADE, 
        related_name='events'
    )
    
    # a Category belongs_to 0 or many Events
    category = models.ForeignKey(
        'Category', 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='events'
    )

    def __str__(self):
        return self.title

    # methods
    def is_full(self):
        """Returns True if registrations have reached capacity."""
        return self.get_registration_count() >= self.capacity

    def get_registration_count(self):
        """Returns the total number of students registered for this event."""
        return self.registrations.count()