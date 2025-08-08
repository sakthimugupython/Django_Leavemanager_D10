from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import LeaveRequest


class LeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leaves/leave_list.html'
    context_object_name = 'leaves'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return LeaveRequest.objects.select_related('employee').order_by('-created_at')
        return LeaveRequest.objects.select_related('employee').filter(employee=user).order_by('-created_at')


class LeaveDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = LeaveRequest
    template_name = 'leaves/leave_detail.html'

    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        return user.is_superuser or user.is_staff or obj.employee == user


class LeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    fields = ['reason']
    template_name = 'leaves/leave_form.html'
    success_url = reverse_lazy('leave-list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        messages.success(self.request, 'Leave request submitted.')
        return super().form_valid(form)


class LeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    fields = ['reason']
    template_name = 'leaves/leave_form.html'
    success_url = reverse_lazy('leave-list')

    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        # Only the owner or superuser can edit (staff cannot edit others)
        return user.is_superuser or obj.employee == user

    def form_valid(self, form):
        messages.success(self.request, 'Leave request updated.')
        return super().form_valid(form)


class LeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = LeaveRequest
    template_name = 'leaves/leave_confirm_delete.html'
    success_url = reverse_lazy('leave-list')

    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        # Only the owner or superuser can delete
        return user.is_superuser or obj.employee == user

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Leave request deleted.')
        return super().delete(request, *args, **kwargs)


@login_required
def approve_leave(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'You are not authorized to approve requests.')
        return redirect('leave-detail', pk=pk)
    leave.status = LeaveRequest.Status.APPROVED
    leave.save()
    messages.success(request, 'Leave request approved.')
    return redirect('leave-detail', pk=pk)


@login_required
def reject_leave(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'You are not authorized to reject requests.')
        return redirect('leave-detail', pk=pk)
    leave.status = LeaveRequest.Status.REJECTED
    leave.save()
    messages.success(request, 'Leave request rejected.')
    return redirect('leave-detail', pk=pk)
