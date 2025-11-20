from rest_framework import permissions
from users.models import User

class IsTaxi(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == "taxi"
    

class IsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == "customer"

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == "admin"
    
class BaseRolePermission(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        user = request.user

        if not user.is_authenticated:
            return False

        if user.user_type == "admin":
            return True

        if user.user_type ==  "taxi" and hasattr(obj,"taxi"):
            return obj.taxi == user   
        
        if user.user_type ==  "customer" and hasattr(obj,"customer"):
            return obj.customer == user   


        return False



class MessagePermission(BaseRolePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if view.action in ["list","create","retrieve","delete"]:
            return True
        return False
    
    
class TripPermission(BaseRolePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.user.user_type == "taxi" and view.action in ["list","create","delete", "retrieve"]:
            return True
        if request.user.user_type == "customer" and view.action in ["list", "retrieve"]:
            return True
        return False

    


