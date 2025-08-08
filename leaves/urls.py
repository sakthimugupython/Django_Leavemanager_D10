from django.urls import path
from .views import (
    LeaveListView, LeaveDetailView, LeaveCreateView, LeaveUpdateView, LeaveDeleteView,
    approve_leave, reject_leave
)

urlpatterns = [
    path('', LeaveListView.as_view(), name='leave-list'),
    path('leave/<int:pk>/', LeaveDetailView.as_view(), name='leave-detail'),
    path('leave/add/', LeaveCreateView.as_view(), name='leave-add'),
    path('leave/<int:pk>/edit/', LeaveUpdateView.as_view(), name='leave-edit'),
    path('leave/<int:pk>/delete/', LeaveDeleteView.as_view(), name='leave-delete'),
    path('leave/<int:pk>/approve/', approve_leave, name='leave-approve'),
    path('leave/<int:pk>/reject/', reject_leave, name='leave-reject'),
]
