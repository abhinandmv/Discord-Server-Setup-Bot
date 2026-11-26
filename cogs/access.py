"""/access: the server owner picks roles that may build and restore the server.

Trusted roles can use /setup, /template apply, /backup and /restore.
/reset and /access itself stay with the owner.
"""

from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from core.permissions import TRUSTED_ROLES_KEY, owner_only

SHOW_HINT = ("These commands are hidden from non-admins in the / menu. To show them to this role, "
             "open **Server Settings → Integrations → {bot}** and allow the role on "
             "`/setup`, `/template`, `/backup` and `/restore`.")


class Access(commands.Cog):
    access = app_commands.Group(name="access", description="Choose roles that can build the server",
                                guild_only=True,
                                default_permissions=discord.Permissions(administrator=True))

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    def _ids(self, guild_id: int) -> list[int]:
        return self.bot.storage.get_json(guild_id, TRUSTED_ROLES_KEY, None) or []

    @access.command(name="add", description="Let a role use /setup, /template apply, /backup and /restore")
    @owner_only()
    async def add(self, interaction: discord.Interaction, role: discord.Role) -> None:
        if role.is_default() or role.managed:
            await interaction.response.send_message(
                "Pick a normal role, not @everyone or a bot's own role.", ephemeral=True)
            return
        ids = self._ids(interaction.guild.id)
        if role.id not in ids:
            self.bot.storage.set_json(interaction.guild.id, TRUSTED_ROLES_KEY, ids + [role.id])
        await interaction.response.send_message(
            f"✅ {role.mention} can now use `/setup`, `/template apply`, `/backup` and `/restore`. "
            "`/reset` stays yours.\n\n" + SHOW_HINT.format(bot=interaction.client.user.name),
            ephemeral=True, allowed_mentions=discord.AllowedMentions.none())

    @access.command(name="remove", description="Take server-building access away from a role")
    @owner_only()
    async def remove(self, interaction: discord.Interaction, role: discord.Role) -> None:
        ids = self._ids(interaction.guild.id)
        if role.id not in ids:
            await interaction.response.send_message(f"{role.mention} isn't trusted.", ephemeral=True,
                                                    allowed_mentions=discord.AllowedMentions.none())
            return
        self.bot.storage.set_json(interaction.guild.id, TRUSTED_ROLES_KEY,
                                  [i for i in ids if i != role.id])
        await interaction.response.send_message(f"🚫 {role.mention} is no longer trusted.",
                                                ephemeral=True,
                                                allowed_mentions=discord.AllowedMentions.none())

    @access.command(name="list", description="Show which roles can build the server")
    @owner_only()
    async def list_(self, interaction: discord.Interaction) -> None:
        roles = [r for i in self._ids(interaction.guild.id) if (r := interaction.guild.get_role(i))]
        text = ("Trusted roles: " + ", ".join(r.mention for r in roles) if roles
                else "No trusted roles yet. Add one with `/access add`.")
        await interaction.response.send_message(text, ephemeral=True,
                                                allowed_mentions=discord.AllowedMentions.none())


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Access(bot))
