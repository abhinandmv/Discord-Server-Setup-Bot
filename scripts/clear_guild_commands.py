"""Remove the bot's server-specific slash commands from one server.

While testing, TEST_GUILD_ID registers commands on your test server only.
After switching to global commands (TEST_GUILD_ID empty), that server would
show every command twice. Run this once to remove the old server-only copies:

    python scripts/clear_guild_commands.py <server id>

Global commands are left alone. The token is read from .env and never printed.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import discord  # noqa: E402

import config  # noqa: E402


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: python scripts/clear_guild_commands.py <server id>")
    if not config.DISCORD_TOKEN:
        sys.exit("DISCORD_TOKEN is not set in .env.")
    guild = discord.Object(id=int(sys.argv[1]))
    client = discord.Client(intents=discord.Intents.none())
    tree = discord.app_commands.CommandTree(client)

    @client.event
    async def setup_hook() -> None:
        tree.clear_commands(guild=guild)
        await tree.sync(guild=guild)  # syncing an empty list removes them
        print(f"Removed this bot's server-only commands from server {guild.id}.")
        await client.close()

    client.run(config.DISCORD_TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
