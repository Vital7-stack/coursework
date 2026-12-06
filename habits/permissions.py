from rest_framework import permissions


class IsOwnerOrReadOnlyPublic(permissions.BasePermission):
    """
    Права доступа по заданию:
    - свои привычки — полный CRUD;
    - чужие привычки — только чтение, и только если они публичные.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:  # GET, HEAD, OPTIONS
            return obj.is_public or obj.user == request.user
        # PUT/PATCH/DELETE — только владелец
        return obj.user == request.user
