"""Permission presets (templates.PRESETS) turned into concrete channel overwrites."""

from __future__ import annotations

from dataclasses import dataclass

import discord
from discord import app_commands

# Permissions the bot needs at server level for /setup. Overwrites can only
# allow/deny permissions the bot itself has, which is why voice/reaction perms
# are here even though the bot never uses them.
REQUIRED_PERMISSIONS: dict[str, str] = {
    "view_channel": "View Channels",
    "manage_channels": "Manage Channels",
    "manage_roles": "Manage Roles",
    "send_messages": "Send Messages",
    "send_messages_in_threads": "Send Messages in Threads",
    "create_public_threads": "Create Public Threads",
    "create_private_threads": "Create Private Threads",
    "embed_links": "Embed Links",
    "attach_files": "Attach Files",
    "read_message_history": "Read Message History",
    "add_reactions": "Add Reactions",
    "connect": "Connect",
    "speak": "Speak",
}

# Shown next to channels in the preview.
PRESET_LABELS: dict[str, str] = {
    "public": "",
    "announcement": "staff post, everyone reads",
    "readonly": "read-only",
    "staff_only": "staff only",
    "tickets": "private: ticket role + creator",
    "locked": "display only",
}

# Presets that the verification gate hides from unverified members. The other
# presets are already hidden from @everyone.
GATEABLE_PRESETS = {"public", "announcement", "readonly", "locked"}


def missing_bot_permissions(perms: discord.Permissions) -> list[str]:
    if perms.administrator:
        return []
    return [label for attr, label in REQUIRED_PERMISSIONS.items() if not getattr(perms, attr)]


def muted_overwrite() -> discord.PermissionOverwrite:
    """Muted: can still read, but can't type, react, use threads or speak."""
    return discord.PermissionOverwrite(
        send_messages=False,
        send_messages_in_threads=False,
        create_public_threads=False,
        create_private_threads=False,
        add_reactions=False,
        speak=False,
    )


def _bot_overwrite() -> discord.PermissionOverwrite:
    # Without this the bot couldn't see hidden channels or post its menus in
    # read-only ones (an @everyone deny beats the bot role's server-level allow).
    # Connect matters for voice channels: Discord won't let a bot edit (e.g.
    # rename a live stat channel) a voice channel it isn't allowed to join.
    return discord.PermissionOverwrite(view_channel=True, send_messages=True, embed_links=True,
                                       read_message_history=True, manage_channels=True,
                                       connect=True)


@dataclass
class PermissionContext:
    guild: discord.Guild
    staff: discord.Role | None
    muted: discord.Role | None
    ticket_role: discord.Role | None
    gate: discord.Role | None = None  # verification: the role that unlocks gated channels


Overwrites = dict[discord.Role | discord.Member, discord.PermissionOverwrite]


def overwrites_for(preset: str, ctx: PermissionContext, *, gated: bool = False) -> Overwrites:
    everyone = ctx.guild.default_role
    ow: Overwrites = {}

    if preset == "public":
        pass
    elif preset == "announcement":
        ow[everyone] = discord.PermissionOverwrite(
            send_messages=False, create_public_threads=False, create_private_threads=False)
        if ctx.staff:
            ow[ctx.staff] = discord.PermissionOverwrite(send_messages=True)
        ow[ctx.guild.me] = _bot_overwrite()
    elif preset == "readonly":
        ow[everyone] = discord.PermissionOverwrite(
            send_messages=False, add_reactions=False, create_public_threads=False,
            create_private_threads=False, send_messages_in_threads=False)
        if ctx.staff:
            ow[ctx.staff] = discord.PermissionOverwrite(send_messages=True)
        ow[ctx.guild.me] = _bot_overwrite()
    elif preset == "staff_only":
        ow[everyone] = discord.PermissionOverwrite(view_channel=False)
        if ctx.staff:
            ow[ctx.staff] = discord.PermissionOverwrite(view_channel=True)
        ow[ctx.guild.me] = _bot_overwrite()
    elif preset == "tickets":
        ow[everyone] = discord.PermissionOverwrite(view_channel=False)
        if ctx.ticket_role:
            ow[ctx.ticket_role] = discord.PermissionOverwrite(
                view_channel=True, send_messages=True, read_message_history=True)
        ow[ctx.guild.me] = _bot_overwrite()
    elif preset == "locked":
        ow[everyone] = discord.PermissionOverwrite(connect=False)
        ow[ctx.guild.me] = _bot_overwrite()
    else:
        raise ValueError(f"Unknown permission preset {preset!r}")

    if gated and ctx.gate is not None and preset in GATEABLE_PRESETS:
        # Only view_channel is allowed for the gate role, never send_messages,
        # so the Muted role's send deny still wins (see muted_overwrite).
        for target, view in ((everyone, False), (ctx.gate, True), (ctx.staff, True)):
            if target is not None:
                current = ow.get(target) or discord.PermissionOverwrite()
                current.view_channel = view
                ow[target] = current
        ow[ctx.guild.me] = _bot_overwrite()

    # Added last so that it doesn't replace another overwrite if Muted somehow equals another key.
    if ctx.muted and ctx.muted not in ow:
        ow[ctx.muted] = muted_overwrite()
    return ow


def is_safe_self_assign_role(role: discord.Role) -> bool:
    """Never let members self-assign a role that carries moderation/admin power."""
    if role.is_default() or role.managed:
        return False
    return (role.permissions.value & discord.Permissions.elevated().value) == 0


def can_hand_out(actor: discord.Member, role: discord.Role) -> bool:
    """Could ``actor`` assign this role themselves? (owner, or Manage Roles and above it)

    Used before turning an *existing* role into a self-assign role: otherwise
    the wizard would let every member grab a role (e.g. a "Verified" access
    role) that even the admin running /setup isn't allowed to give out.
    """
    if actor.guild.owner_id == actor.id:
        return True
    return actor.guild_permissions.manage_roles and role < actor.top_role


def grantable_by(actor: discord.Member | None, wanted: discord.Permissions) -> discord.Permissions:
    """Permissions ``actor`` may put on a new role: Discord itself only lets you
    grant permissions you hold, and the bot must not be a way around that."""
    if actor is None:
        return discord.Permissions.none()
    if actor.guild.owner_id == actor.id or actor.guild_permissions.administrator:
        return wanted
    return discord.Permissions(wanted.value & actor.guild_permissions.value)


def is_access_role(role: discord.Role) -> bool:
    """True if any channel overwrite *allows* something for this role, i.e. the
    role unlocks channels (staff, ticket, "Verified"-style roles)."""
    return any(allow.value for ch in role.guild.channels
               if (ow := ch.overwrites.get(role)) is not None
               for allow, _deny in [ow.pair()])


# --------------------------------------------------------------------------- #
# Who may run which command
# --------------------------------------------------------------------------- #
class NotServerOwner(app_commands.CheckFailure):
    def __init__(self) -> None:
        super().__init__("Only the server owner can use this command.")


def is_server_owner(member: discord.abc.User, guild: discord.Guild | None) -> bool:
    return guild is not None and guild.owner_id == member.id


def owner_only():
    """Commands that build, delete or rebuild the server: the owner only.

    Discord can't hide a command from everyone but the owner, so these are also
    marked Administrator-only (hidden from regular members) and checked here.
    """
    async def predicate(interaction: discord.Interaction) -> bool:
        if not is_server_owner(interaction.user, interaction.guild):
            raise NotServerOwner()
        return True
    return app_commands.check(predicate)


class NotTrusted(app_commands.CheckFailure):
    def __init__(self) -> None:
        super().__init__("Only the server owner or a trusted role can use this command.")


TRUSTED_ROLES_KEY = "trusted_roles"  # guild setting: role IDs added with /access add


def is_trusted(member: discord.abc.User, guild: discord.Guild | None, storage) -> bool:
    """The server owner, or a member holding a role the owner trusted with /access."""
    if guild is None:
        return False
    if is_server_owner(member, guild):
        return True
    trusted = set(storage.get_json(guild.id, TRUSTED_ROLES_KEY, None) or [])
    return any(role.id in trusted for role in getattr(member, "roles", []))


def trusted_only():
    """Building and restoring: the owner, or roles the owner trusted (/reset stays owner_only).

    Like owner_only, these are marked Administrator-only so regular members don't
    see them; the owner can show them to a trusted role under Server Settings ->
    Integrations.
    """
    async def predicate(interaction: discord.Interaction) -> bool:
        if not is_trusted(interaction.user, interaction.guild, interaction.client.storage):
            raise NotTrusted()
        return True
    return app_commands.check(predicate)


# Moderation commands -> the Discord permission a moderator needs. The staff
# role /setup creates (templates.DEFAULT_ROLES["staff"]) has all of these, so
# giving someone that role is all it takes to make them a moderator.
MOD_COMMAND_PERMISSIONS: dict[str, str] = {
    "mute": "moderate_members",
    "unmute": "moderate_members",
    "warn": "moderate_members",
    "warnings": "moderate_members",
    "clearwarnings": "moderate_members",
    "purge": "manage_messages",
    "lockdown": "moderate_members",
    "unlock": "moderate_members",
    "giveaway": "moderate_members",
    "announce": "manage_messages",
    "remind_channel": "manage_messages",
}


def mod_command(name: str):
    """Hide the command from members without the permission, and enforce it."""
    perm = {MOD_COMMAND_PERMISSIONS[name]: True}

    def decorator(func):
        func = app_commands.default_permissions(**perm)(func)
        return app_commands.checks.has_permissions(**perm)(func)
    return decorator
