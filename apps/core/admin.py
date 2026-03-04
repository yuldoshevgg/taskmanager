"""
Django admin configuration for the core application.

Each model is registered with professional list views, search fields,
and sidebar filters to make content management straightforward.
"""

from django.contrib import admin

from .models import Membership, Task, Team


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    """Admin view for the Team model."""

    list_display = ("name", "description", "member_count", "created_at")
    search_fields = ("name", "description")
    readonly_fields = ("created_at",)
    ordering = ("name",)

    @admin.display(description="Members")
    def member_count(self, obj: Team) -> int:
        """Return the total number of members in the team."""
        return obj.memberships.count()


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin view for the Task model."""

    list_display = ("title", "status", "assigned_to", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "description", "assigned_to__username")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    list_select_related = ("assigned_to",)


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    """Admin view for the Membership join model."""

    list_display = ("user", "team", "joined_at")
    list_filter = ("team", "joined_at")
    search_fields = ("user__username", "team__name")
    readonly_fields = ("joined_at",)
    ordering = ("team", "user")
    list_select_related = ("user", "team")
