from django.db import models
from django.contrib.auth.models import User


class LeaveRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'

    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leave_requests')
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee.username} - {self.get_status_display()}"


class EmployeeUser(User):
    class Meta:
        proxy = True
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'


class StaffUser(User):
    class Meta:
        proxy = True
        verbose_name = 'Staff'
        verbose_name_plural = 'Staff'
