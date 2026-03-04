"""
Core domain models for the TaskManager application.

Relationships:
    - Task ──(Many-to-One)──► User   (many tasks can belong to one user)
    - User ◄──(Many-to-Many, through Membership)──► Team
"""

from django.contrib.auth.models import User
from django.db import models


class Team(models.Model):
    """
    Represents a group of users who collaborate on tasks.

    A team can have many members through the Membership join model,
    which implements the Many-to-Many relationship between User and Team.
    """

    name = models.CharField(
        max_length=150,
        unique=True,
        help_text="Unique display name for the team.",
    )
    description = models.TextField(
        blank=True,
        help_text="Optional description of the team's purpose.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the team was created.",
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "Team"
        verbose_name_plural = "Teams"

    def __str__(self) -> str:
        return self.name


class Task(models.Model):
    """
    Represents a unit of work assigned to a specific user.

    Implements a Many-to-One relationship with the built-in User model:
    many Task records can be assigned to the same user, but each task
    has exactly one assigned user.
    """

    STATUS_PENDING = "Pending"
    STATUS_IN_PROGRESS = "In Progress"
    STATUS_DONE = "Done"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_IN_PROGRESS, "In Progress"),
        (STATUS_DONE, "Done"),
    ]

    title = models.CharField(
        max_length=255,
        help_text="Short, descriptive title of the task.",
    )
    description = models.TextField(
        blank=True,
        help_text="Detailed description of what needs to be done.",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
        help_text="Current lifecycle status of the task.",
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tasks",
        help_text="The user responsible for completing this task.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the task was created.",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self) -> str:
        return f"{self.title} [{self.status}]"


class Membership(models.Model):
    """
    Join model that realises the Many-to-Many relationship between User and Team.

    Instead of a plain ManyToManyField, an explicit through model is used so
    that extra metadata (joined_at) can be stored per relationship.

    Constraints:
        - A user can only belong to a given team once (unique_together).
    """

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="memberships",
        help_text="The user who is a member of the team.",
    )
    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name="memberships",
        help_text="The team the user belongs to.",
    )
    joined_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the user joined the team.",
    )

    class Meta:
        ordering = ["team", "user"]
        verbose_name = "Membership"
        verbose_name_plural = "Memberships"
        unique_together = ("user", "team")

    def __str__(self) -> str:
        return f"{self.user.username} → {self.team.name}"
