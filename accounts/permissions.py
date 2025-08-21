from rest_framework.permissions import BasePermission

class IsSelfProfile(BasePermission):
    """Allow only the owner to access their own profile (we fetch request.user.profile)."""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated