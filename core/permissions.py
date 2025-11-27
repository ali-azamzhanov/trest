from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Allow safe methods for any request
        if request.method in permissions.SAFE_METHODS:
            return True
        # Must be authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        # Admin can edit/delete
        if getattr(request.user, "role", None) == "admin":
            return True
        # Owner can edit/delete
        return obj.owner_id == getattr(request.user, "id", None)
