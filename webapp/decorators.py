from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def role_required(*allowed_roles):
    """Redirect unauthenticated users to login. Redirect authenticated users
    without the required role to the home page with an error message."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            try:
                role = request.user.customuserprofile.role
            except Exception:
                messages.error(request, 'Access denied.')
                return redirect('index')
            if role in allowed_roles:
                return view_func(request, *args, **kwargs)
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('index')
        return wrapper
    return decorator


def staff_permission_required(permission_field):
    """Allow admins and staff who have the specified permission flag set.
    Redirect everyone else with an error message."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            try:
                role = request.user.customuserprofile.role
            except Exception:
                messages.error(request, 'Access denied.')
                return redirect('index')
            if role == 'admin':
                return view_func(request, *args, **kwargs)
            if role == 'staff':
                try:
                    if getattr(request.user.staffpermission, permission_field, False):
                        return view_func(request, *args, **kwargs)
                except Exception:
                    pass
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('index')
        return wrapper
    return decorator
