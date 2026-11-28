# 🧙 Discord Server Setup Wizard

[![Python](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![discord.py](https://img.shields.io/badge/discord.py-2.x-5865F2?logo=discord&logoColor=white)](https://github.com/Rapptz/discord.py)
[![Docker](https://img.shields.io/badge/docker-ready-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A Discord bot that builds a complete, themed server for you, then helps run it. Run `/setup`, answer a few interactive questions (buttons, menus and pop-up forms), and the bot creates styled roles, categories and channels with permissions already set up. It also runs the server day to day:
- **Members:** verification, welcome messages, reaction roles, leveling, giveaways, suggestions, birthdays and join-to-create voice rooms.
- **Moderators:** support tickets, moderation with automatic escalation, lockdowns, Discord AutoMod, and a log of edited and deleted messages.
- **Admins:** live stats, announcements and reminders, plus backups, restore and reusable server templates.

Built with [discord.py](https://github.com/Rapptz/discord.py) 2.x and SQLite. No external services needed.

**[Features](#-features) · [Installation](#-installation) · [Commands](#commands) · [Customising](#-customising) · [Troubleshooting](#%EF%B8%8F-troubleshooting) · [Running 24/7](#%EF%B8%8F-running-247)**

---

## ✨ Features

- **Interactive wizard:** server type → features → details → follow-up questions → fresh start or keep existing → preview → build with a live progress bar.
- **7 themed server types**, each with its own coloured roles, emoji channel names, category names, welcome message and **rules**:

  | Type | Roles (top → bottom) | Level rewards | Example channels |
  |---|---|---|---|
  | 🎮 Gaming | 🏆 Champion, 🎮 Game Master, 📺 Streamer, 🕹️ Player | 🎯 Rookie (3) → ⚔️ Veteran (10) → 🔥 Pro Player (25) | `🔍┃lfg`, `🎬┃clips`, `🎧 Squad 1` |
  | 🐉 Fantasy / Anime | 👑 King, 👸 Queen, ⚔️ Knight, 🪓 Viking | 🏹 Ranger (5) → 🐉 Dragon Rider (15) → 🧙 Archmage (30) | `📯┃royal-decrees`, `🍺┃tavern-chat`, `🗝️┃enter-the-realm` |
  | 📚 Study group | 🎓 Professor, ✏️ Note Taker, 📖 Scholar | 🌱 Freshman (3) → 📗 Sophomore (10) → 🧠 Top Scholar (25) | `📝┃study-chat`, `📘┃math`, `🔕 Focus Room 1` |
  | 🎬 Creator / YouTube | 🎬 Creator, 🛠️ Crew, 💎 Subscriber, 🎨 Artist, ⭐ Fan | 🌱 Regular Viewer (3) → 🔥 Superfan (15) | `🎥┃uploads`, `💡┃feedback`, `🤝┃collabs` |
  | 💬 General hangout | 🌟 Guardian, 🎉 Party Starter, 🌸 Resident | 🌱 Newbie (3) → 💫 Regular (10) → 🏅 Legend (30) | `🌀┃off-topic`, `👋┃introductions` |
  | 💼 Work / Team | 🏛️ Founder, 🧑‍💼 Manager, 🧠 Team Lead, 👔 Team Member, 🤝 Guest | 🌱 New Hire (3) → ⭐ Rising Star (10) → 🏆 MVP (25) | `📋┃standup`, `✅┃tasks`, `📞 Meeting Room 1` |
  | 📖 Manga Scans | 👑 Group Leader, 🖋️ Scan Team, 🈂️ Translator, 📦 Raw Provider, 💎 Supporter, 📖 Reader | 🌱 New Reader (3) → 🔖 Avid Reader (10) → 📚 Bookworm (25) | `🗂️┃projects`, `📥┃scan-requests` (6 h slowmode), hidden `🈂️┃translation` |

  Each type also has its own welcome message and rules, posted in the rules channel. For example, Fantasy greets newcomers with *"A new traveler approaches the castle gates!"* and posts **⚖️ The Laws of the Realm**. Work posts a **📘 Team Handbook** and has verification on by default. Manga Scans uses `-=Name=-` category headers and a staff-only workroom for the translation team.

- **Permissions handled for you**
  - Announcements: everyone reads, only staff post.
  - Rules and welcome: read-only.
  - Staff area: hidden from everyone except staff.
  - **🔇 Muted** role: can't type, react, use threads or speak anywhere.
- **🎫 Support tickets**
  - Members open a private ticket with a button. Only the member and the mods can see it.
  - **Only mods can close tickets.**
  - The tickets category appears only while a ticket is open.
- **✅ Verification gate:** new members only see the welcome, rules and verify channels until they click **Verify**. Without it, new members get the member role automatically.
- **👋 Welcome messages:** a themed greeting for every new member.
- **✨ Reaction roles:** a dedicated channel with one message per group (e.g. Platform, Pings, Name color), emoji already added. React to get a role, un-react to drop it. "Pick one" groups swap your role when you choose another, and groups with "color" in the name get coloured roles. Every type except Work has its own themed set, e.g. Fantasy's *🎖️┃choose-your-path* has a Class, an Allegiance (🐲 House of Flame, 🌊 House of Tides…), favourite genres and pings.
- **⭐ Leveling:** members earn XP for chatting and unlock the theme's rank roles. `/rank` and `/leaderboard` show progress.
- **📊 Live stats:** locked voice channels showing the member and boost counts, updated every 10 minutes.
- **🛡️ Moderation:** `/mute` (with optional duration), `/unmute`, `/warn`, `/warnings`, `/clearwarnings`, `/purge`, and `/lockdown` / `/unlock` for raids. Warnings escalate automatically: 3 warnings is a 1-hour mute, 5 a 1-day mute, 7 a 1-week mute. Every action, ticket, join and leave goes to the **mod-log** channel.
- **🤖 AutoMod:** sets up Discord's built-in filter to block slurs, sexual content, spam, mass mentions and scam links, with alerts in the mod log. Because Discord runs the filter, it works even while the bot is offline.
- **📝 Message log:** edited and deleted messages, with the old text, go to a staff-only message-log channel.
- **➕ Join-to-create voice:** join "Create a room" to get your own themed voice channel (e.g. *🐉 Kiri's Lair*), deleted when everyone leaves. The owner can rename it and set a user limit.
- **🎉 Giveaways:** `/giveaway start`, entered with a button. Winners are drawn automatically, and a **🔁 Reroll** button lets the host pick a new winner if someone doesn't claim their prize.
- **💡 Suggestions:** `/suggest` posts an idea for 👍/👎 voting, and staff approve or decline it with a note. The author is DM'd the decision.
- **🎂 Birthdays:** `/birthday set`. On the day, members get a 🎂 Birthday role and a themed shout-out.
- **📣 `/announce`** (styled announcements with optional images, e.g. a donation QR code), **⏰ `/remind`** (personal or repeating channel reminders), and **❓ `/help`** (shows only the commands you can use).
- **🧹 Fresh start (optional):** deletes all existing channels and builds from scratch. You must type `DELETE` to confirm.
- **💾 Backups:** the layout is saved automatically before anything deletes channels, and `/restore` brings it back. `/backup` saves one any time.
- **📐 Templates:** save a server's layout and apply it in another server. Export it as a file to share.
- **🔑 Shared access:** the owner can trust roles with `/access` so their team can run `/setup`, `/backup`, `/restore` and `/template apply`. `/reset` stays owner-only.
- **Safe**
  - Everything the bot creates is tracked in SQLite.
  - `/reset` removes **only** what the bot made.
  - Before building, the bot checks for duplicate names and asks whether to skip or create them anyway.
  - API calls are rate-limited and retried on failure.
  - The bot checks its own permissions first.
  - A wizard times out after 10 minutes of inactivity.
- **Survives restarts:** role menus, verify and ticket buttons, and timed mutes keep working after the bot restarts.
- **Easy to extend:** all server types, features, roles and channels live in [`templates.py`](templates.py).

---

## 🚀 Installation

**First time?** Follow the step-by-step guide in **[setup.md](setup.md)**. It covers the Developer Portal, inviting the bot, `.env` and running it, plus troubleshooting.

Short version:

```bash
git clone https://github.com/abhinandmv/Discord-Server-Setup-Bot.git
cd Discord-Server-Setup-Bot

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env               # then fill in DISCORD_TOKEN and TEST_GUILD_ID
python bot.py
```

### Configuration (`.env`)

| Variable | Required | Description |
|---|---|---|
| `DISCORD_TOKEN` | ✅ | Bot token (Developer Portal → Bot → Reset Token) |
| `TEST_GUILD_ID` | – | Your server's ID. Slash commands sync there **instantly**. Leave empty to sync globally (up to 1 hour). |
| `DATABASE_PATH` | – | The SQLite database: created items, settings, backups, templates, XP and warnings (default `data/bot.db`) |

`.env` and `data/` are git-ignored. **Never commit your token.**

### Developer Portal settings

- **Bot** tab: turn **on Server Members Intent** and **Message Content Intent**; the bot won't start without them. Server Members is for welcome messages, verification, auto-role and the join/leave log. Message Content is for logging edited and deleted messages. Presence can stay off. Turn off **Requires OAuth2 Code Grant**.
- **Invite URL** (replace `YOUR_APPLICATION_ID`):

  ```
  https://discord.com/oauth2/authorize?client_id=YOUR_APPLICATION_ID&permissions=1477904034928&scope=bot+applications.commands
  ```

  - **Scopes:** `bot` and `applications.commands`
  - **Permissions:**
    - Manage Channels, Manage Roles, View Channels
    - Send Messages (+ in Threads), Create Public/Private Threads
    - Embed Links, Attach Files, Read Message History, Add Reactions
    - Connect, Speak
    - Manage Messages, Timeout/Mute/Deafen/Move Members, Manage Nicknames (so the staff role can be given these)
    - Manage Server (to set up AutoMod and pause invites during a lockdown)

> ⚠️ **After inviting**, open Server Settings → Roles and drag the bot's role to the **top**. Discord only lets a bot manage roles below its own.

---

## 📖 Using the bot

### Commands

Who can use what is decided by the bot. The only thing to configure is which roles you trust to build the server.

**🔒 Server owner (and trusted roles).** These build, delete or rebuild the server, so even admins can't run them unless you trust their role. They're hidden from regular members.

| Command | Who | What it does |
|---|---|---|
| `/setup` | Owner + trusted | Runs the setup wizard. Only you can see the wizard messages. |
| `/backup` | Owner + trusted | Saves the current channel layout. The 10 newest backups are kept. |
| `/restore` | Owner + trusted | Pick a backup and rebuild the channels from it (asks you to type `DELETE`). |
| `/template apply` | Owner + trusted | Builds one of your templates in this server. |
| `/reset` | Owner only | Deletes everything the bot created, after you confirm. |
| `/access add role` · `/access remove role` · `/access list` | Owner only | Choose which roles are trusted. Trusted roles still can't do more than their own Discord permissions allow. To show the hidden commands to a trusted role, allow it under **Server Settings → Integrations → the bot**. |

**🛡️ Moderators.** Anyone with the staff role `/setup` creates (e.g. ⚔️ Knight, 🎮 Game Master, 🧑‍💼 Manager) can use these: that role already has the permissions below. To make someone a moderator, just give them the staff role.

| Command | Needs | What it does |
|---|---|---|
| `/mute @member [duration] [reason]` | Timeout Members | Gives them the Muted role, e.g. `10m`, `2h`, `3d`, or until `/unmute`. Leaving and rejoining doesn't remove it. |
| `/unmute @member` | Timeout Members | Removes the mute. |
| `/warn @member reason` | Timeout Members | Records a warning and DMs them. |
| `/warnings @member` · `/clearwarnings @member` | Timeout Members | Shows or clears their warnings. |
| `/purge amount [@member]` | Manage Messages | Deletes up to 100 recent messages here, optionally only from one member. |
| `/lockdown [channel/server] [pause_invites] [reason]` | Timeout Members | Stops everyone except staff from talking. The server-wide version can also pause new joins. |
| `/unlock [channel/server]` | Timeout Members | Ends the lockdown and restores the exact previous permissions. |
| `/giveaway start prize duration [winners]` · `/giveaway end id` | Timeout Members | Runs a giveaway in this channel. Only the host or the owner can end it early or reroll. |
| `/announce [#channel] [ping] [image] [thumbnail]` | Manage Messages | Opens a form for a styled announcement (title, message, colour, footer). Attach an image (e.g. a QR code) or thumbnail and it's uploaded with the post; nothing is saved by the bot. Pinging @everyone needs that permission too. |
| `/remind channel #channel when text [repeat]` | Manage Messages | Repeating channel reminders, e.g. a weekday standup at `09:00` with `utc_offset +5:30`. |

Mods can't target the server owner, bots, themselves, or anyone whose highest role is equal to or above theirs.

**👥 Everyone**

| Command | What it does |
|---|---|
| `/rank [@member]` | Shows level, XP progress, rank and the next reward. |
| `/leaderboard` | The top 10 most active members. |
| `/help` | Lists the commands you can use. |
| `/suggest idea` | Posts a suggestion for everyone to vote on. |
| `/birthday set` · `remove` · `upcoming` | Your birthday (no year), and who's celebrating soon. |
| `/remind me when text [repeat]` · `list` · `delete` | DM reminders, e.g. `when: 2h` or `when: 09:00`. |
| `/template save` | Saves the layout of a server you're in as **your** template (only channels you can see). |
| `/template list` · `delete` | Your saved templates. They belong to you, not to a server. |
| `/template export` · `import` | Download a template as a `.json` file, or add one someone shared with you. |

So anyone can copy a server's layout they like and build it in their own server with `/template apply`.

### For the server owner: setting up your server

1. **Type `/setup`** in any channel and press Enter.
2. **Pick a server type** (Gaming, Fantasy / Anime, Study group, Creator / YouTube, General hangout, Work / Team or Manga Scans). This decides the role names, colours and channel theme.
3. **Choose features** by clicking their buttons (green = on, grey = off). With **Rules & welcome**, the theme's rules are posted in the rules channel for you. Sensible defaults are pre-selected; click to turn things on or off, then press **Next**:

   | Feature | What you get |
   |---|---|
   | 📢 Announcements | A channel only staff can post in |
   | 📜 Rules & welcome | Read-only rules channel and a welcome channel that greets newcomers |
   | ✅ Verification gate | A verify button; everything else stays hidden until members click it |
   | 📅 Events | Events channel, event chat and a stage voice channel |
   | 🔊 Voice hangouts | Casual voice channels |
   | 🎫 Support tickets | A button members click to open private tickets |
   | 🖼️ Media/memes | Media and memes channels |
   | 🛡️ Staff area | A private category only staff can see |
   | ✨ Reaction roles | A dedicated channel where members react with emoji to get roles |
   | ⭐ Leveling | XP for chatting, a level-ups channel and themed rank rewards |
   | 📊 Live server stats | Locked voice channels showing member and boost counts |
   | 🛡️ AutoMod | Discord's filter blocks slurs, spam, mass mentions and scam links |
   | ➕ Join-to-create voice | A "Create a room" channel that makes personal voice rooms |
   | 💡 Suggestions | A suggestions channel fed by `/suggest` |
   | 🎂 Birthdays | A birthdays channel and a 🎂 Birthday role for the day |

4. **Fill in the details form.** The staff and member role names are pre-filled with the theme (e.g. `⚔️ Knight` / `🪓 Viking`). Change them if you like. You can also add extra channels, comma-separated (e.g. `art, 🎲 board games`).
5. **Answer the follow-up questions.** They only appear when relevant:
   - **Support tickets:** which role can see and close tickets (usually your staff role).
   - **Study group:** your subjects. Each one becomes a channel.
   - **Reaction roles:** one group per line, e.g.

     ```
     Platform: 🖥️ PC, 🎮 Console
     Name color (pick one): 🔴 Red, 🔵 Blue, 🟢 Green
     ```

     Each group becomes its own message in the reaction-roles channel (up to 5 groups, 20 roles in total). Start each role name with the emoji to react with; otherwise the bot picks one. **(pick one)** allows only one role from that group. In a group with "color" in the name, 🔴 🟠 🟡 🟢 🔵 🟣 🟤 ⚫ ⚪ also set the role's colour.
6. **Choose how to build:**
   - **🧹 Fresh start:** deletes **all** existing channels and categories (and roles the bot made earlier), then builds everything new. Your other roles are kept. The old layout is **backed up first**, so `/restore` can bring the channels back, but their **messages are gone for good**.
   - **➕ Keep existing:** leaves your current channels alone and adds the new ones. If something with the same name already exists, you choose to **skip** it (reuse it) or **create it anyway**.
7. **Review the preview.** It lists every role, category and channel. Press **✅ Confirm & build**, **✏️ Edit** to start over (your answers are remembered), or **Cancel** (nothing is created).
   - For a fresh start you'll be asked to **type `DELETE`** to confirm.
8. **Watch it build.** A progress bar shows each step. With a fresh start, the summary is posted in your new staff channel, because the channel you ran `/setup` in has been deleted.

### After setup: what to do next

- **Let your team help (optional):** `/access add role:<team role>` lets that role run `/setup`, `/backup`, `/restore` and `/template apply`. Then allow the role on those commands under **Server Settings → Integrations → the bot** so they appear in its `/` menu.
- **Give your moderators the staff role** (e.g. ⚔️ Knight, 🎮 Game Master). It has moderation powers: delete messages, time out, mute/move in voice, change nicknames.
- **Hand out the cosmetic ranks yourself** (e.g. 👑 King, 👸 Queen, 🏆 Champion). They're displayed separately and coloured but carry no extra permissions.
- **Check the rules.** The bot posts a themed set. Edit them in `templates.py` (`"rules"`) before running `/setup`, or post your own; the rules channel is read-only for members, but staff can post in it.
- **Existing members and the member role:** new members get it automatically (or by clicking Verify). People who were already in the server need to click **Verify**, or you can give them the role by hand.
- **Hand out level rewards?** No need: members earn them by chatting.

### For members

- **Verify** (if the server uses it): read the rules, then click **✅ I've read the rules, let me in**.
- **Pick your roles:** in the reaction-roles channel (e.g. `✨┃reaction-roles` or `🎖️┃choose-your-path`), click an emoji under a message to get that role, and click it again to drop it. In a "pick one" message, choosing another emoji swaps your role.
- **Level up:** chat to earn XP (once a minute counts). Check `/rank` and `/leaderboard`.
- **Get help:** in the support channel (e.g. `🎫┃open-a-ticket`), click **🎫 Open a ticket**. A private channel opens that only you and the mods can see. Describe your issue there. You can have one open ticket at a time.

### For moderators

- **Closing tickets:** when an issue is resolved, click **🔒 Close ticket (staff)** in the ticket channel. It's deleted after 5 seconds. Members can't close their own tickets. When the last ticket is closed, the tickets category disappears too.
- **Muting someone:** `/mute @member 30m spamming`. They can still read but can't type, react, create threads or speak in voice. Leave out the duration to mute until `/unmute`.
- **Everything is logged** in the mod-log channel (e.g. `📋┃mod-log`, `📋┃royal-records`): mutes, warnings, purges, tickets, verifications, joins and leaves.
- **Staff channels:** the staff category (e.g. `🛡️ STAFF ROOM`, `🗡️ ROYAL COUNCIL`) is visible only to the staff role.

### Undoing everything

Run `/reset`. It lists what the bot created and asks for confirmation, then deletes only those items: roles, categories, channels (including open tickets) and its own messages. Anything made by people, or existing items the wizard reused, is left alone.

> To bring back the channels a **fresh start** removed, use `/restore` and pick the backup called "Before fresh start". Restoring replaces the current channels (which are backed up too) but doesn't touch roles, so run `/reset` first if you also want the bot's roles gone. Messages can't be restored.

---

## 🎨 Customising

Everything lives in [`templates.py`](templates.py). No other code needs to change.

- **New server type:** add an entry to `SERVER_TYPES`:
  - `label`, `emoji`, `description`
  - `staff_role` / `staff_color`, `member_role` / `member_color`
  - themed `roles` (use `"above_staff": True` for cosmetic top ranks, `"level": 10` for a leveling reward)
  - `welcome_message` (with a `{user}` placeholder)
  - `rules`: `{"title": ..., "items": [(emoji, rule, details), ...]}`
  - `channels`, `default_features`, `default_reaction_roles` (one group per line)
  - optionally `category_names` and `renames` to re-theme shared channels, e.g. `"announcements": ("📯", "royal-decrees")`
- **New feature:** add an entry to `FEATURES` with its `channels` and optional `followups`.
- **New category:** add it to `CATEGORIES` with a permission preset (`public`, `announcement`, `readonly`, `staff_only`, `tickets` or `locked`).
- **Channels:** use `text(name, category, preset, emoji="📢")` and `voice(name, category, emoji="🔊")`. Text channels are shown as `📢┃name`. Pass `ungated=True` to keep a channel visible before members verify, and `slowmode=3600` (seconds, up to 21600) to rate-limit it.
- **Leveling speed:** `XP_PER_MESSAGE` and `XP_COOLDOWN_SECONDS`.
- **Warning escalation:** `WARN_ESCALATION`, e.g. `[(3, 3600), (5, 86400)]` means 3 warnings = 1-hour mute.
- **AutoMod:** `AUTOMOD_BLOCKED_KEYWORDS` (scam phrases, `*` = wildcard) and `AUTOMOD_MENTION_LIMIT`.
- **Themed text:** each server type's `room_name` (join-to-create rooms) and `birthday_message`.

`templates.validate()` runs at startup and reports typos such as an unknown category, preset, feature or renamed channel.

---

## 🗂️ Project structure

```
bot.py              entry point: loads cogs, syncs slash commands
config.py           reads .env
templates.py        server types, features, categories, channels and roles
core/
  plan.py           wizard answers + templates -> concrete Plan; role groups; duplicate detection
  builder.py        runs a Plan: backup, fresh start, creation, retries, tracking, progress
  layout.py         snapshot a server's layout; rebuild it (restore / templates)
  wipe.py           deleting channels and old bot roles (shared by setup, restore, templates)
  permissions.py    permission presets + verification gate -> overwrites; safety checks
  storage.py        SQLite: tracked items, settings, backups, templates, XP, warnings, mutes
  modlog.py         posts events to the mod-log channel
  retry.py          retry helper for rate limits / server errors
  ui.py             embed helpers, progress bar, DELETE confirmation
cogs/
  wizard.py         /setup
  reset.py          /reset
  backup.py         /backup, /restore
  server_templates.py  /template save|list|apply|delete|export|import
  role_menu.py      reaction roles (role menus from older versions still work)
  tickets.py        open/close tickets, on-demand ticket category
  welcome.py        welcome messages, verify button, auto-role, join/leave log
  leveling.py       XP, level rewards, /rank, /leaderboard
  stats.py          live member/boost count channels
  moderation.py     /mute, /unmute, /warn (+ escalation), /warnings, /clearwarnings, /purge,
                    /lockdown, /unlock
  temp_voice.py     join-to-create voice rooms
  giveaways.py      /giveaway with enter and reroll buttons
  suggestions.py    /suggest with voting and staff approve/decline
  birthdays.py      /birthday, daily birthday role and shout-out
  announce.py       /announce (with optional image uploads)
  access.py         /access: roles the owner trusts to build the server
  reminders.py      /remind
  message_log.py    edited/deleted message log
  help.py           /help
Dockerfile          container image for running 24/7
scripts/
  clear_guild_commands.py  remove test-server-only commands after going global
setup.md            step-by-step first-time setup guide
deploy.md           hosting 24/7 and using the bot in many servers
```

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| Bot exits with "needs two privileged intents" | Developer Portal → Bot → turn on **Server Members Intent** and **Message Content Intent** → Save, then start it again. |
| Log repeats "session has been invalidated" and the bot never comes online | **Message Content Intent** (or Server Members) is off. Turn it on (Developer Portal → Bot), save, and restart. After 45 seconds the bot also logs this hint. |
| "AutoMod was skipped" | Give the bot's role **Manage Server** (Server Settings → Roles), or re-invite it with the link above, then run `/setup` again. |
| `/setup` doesn't appear | Check `TEST_GUILD_ID`, then reload Discord (Ctrl/Cmd+R). The invite must include `applications.commands`. |
| "I'm missing some permissions" | Re-invite with the URL above, or enable the listed permissions on the bot's role. |
| Roles fail to create or assign | Drag the bot's role to the top of the role list. |
| A member can see a hidden channel | Check they don't have **Administrator**. Admins see every channel. |
| A reaction doesn't give a role | The bot must be online, and its role must be above that role. |
| No welcome message / auto-role | Turn on **Server Members Intent**, and make sure the bot's role is above the member role. |
| Stat channels don't update | They refresh every 10 minutes; Discord allows only 2 renames per channel per 10 minutes. |
| `CERTIFICATE_VERIFY_FAILED` (macOS) | Run `"/Applications/Python 3.x/Install Certificates.command"` once. |

More in [setup.md](setup.md#troubleshooting).

---

## ⚠️ Notes and limits

- **Message log** only knows the old text of messages the bot saw while running (it remembers the last 5,000). Older ones show "(not in my memory)".
- **Birthdays, giveaways and reminders** use UTC. Reminders accept a `utc_offset` for times of day, and every time shown is a Discord timestamp that appears in each person's own time zone.
- **Server-wide lockdown** turns off sending for @everyone. Channels that explicitly allow @everyone to send (made by hand) stay open, so lock those individually.
- **Fresh start** can't delete the rules or updates channels that Discord requires on **Community** servers. They're skipped and listed as a warning.
- **Muted** is applied to every pre-existing channel, one API call each, so this is slow on very large servers.
- **Reaction roles** only use the emoji already on each message; members can't add new ones there. If a moderator removes a reaction role by hand, the member's reaction stays until they click it again.
- **Verification** hides channels from members who haven't verified, including people who were already in the server. Admins and the staff role always see everything.
- **Backups and templates** hold channel names, order, topics, settings and permissions, but not messages. Restoring rebuilds stage channels as voice channels.
- **Templates** only include channels the person saving them can see, and never include member-specific permissions.
- **Permission safety:** `/reset` and `/access` are **server-owner only**; `/setup`, `/backup`, `/restore` and `/template apply` are for the owner and roles they trusted with `/access`. The checks below still apply as a second layer, so the bot never does more than the person asking could do themselves:
  - New roles only get permissions that the person running `/setup` has.
  - Fresh start and `/reset` won't delete roles above that person's highest role.
  - An existing role is only made a reaction role or level reward if it has no moderator/admin permissions, doesn't unlock any channels, **and** the person running `/setup` could assign it themselves.
  - Restore and template permissions are capped the same way: nothing is granted that the person running it doesn't have, and channel permissions for roles at or above their highest role are left out.
  - Fresh start, `/restore` and `/template apply` only delete channels the person running them can see and manage. Hidden channels are left alone.
  - If a fresh start can't delete every old channel, verification stays on (no auto-role), so surviving members-only channels never open up by accident.
  - The verify button, auto-role, level rewards and `/mute` re-check each role every time. If someone later gives that role moderator permissions, the bot stops handing it out.
- **Role icons** (images next to names) need Server Boost level 2, so the role emoji are part of the names instead.
- **Limits per run:** 10 extra channels, 20 subjects, 20 reaction roles in up to 5 groups.
- **Offline behaviour:** buttons, reaction roles, tickets, welcomes and leveling need the bot running. Channels, roles, posted messages, slowmode and AutoMod stay in place while it's offline.

---

## ☁️ Running 24/7

> **Using the bot in several servers, or hosting it properly?** Follow the step-by-step **[deploy.md](deploy.md)**. It covers global commands, invite links, Railway, a free VPS or a Raspberry Pi, updates, backups and Discord verification.

The bot only works while `python bot.py` is running, so it goes offline when your computer sleeps. To keep it online, run it on an always-on machine. The included `Dockerfile` works almost anywhere.

**Any machine with Docker** (a VPS, a home server, a Raspberry Pi 4/5):

```bash
docker build -t setup-bot .
docker run -d --name setup-bot --restart unless-stopped \
  --env-file .env -v setup-bot-data:/app/data setup-bot
docker logs -f setup-bot          # watch it start
```

The `-v setup-bot-data:/app/data` volume keeps the database (tracked items, backups, XP, warnings) when you rebuild or update the container.

**Railway** (no server to manage):

1. Push this repo to GitHub (your `.env` stays local; it's git-ignored).
2. On [railway.com](https://railway.com), choose **New Project → Deploy from GitHub repo** and pick this repo. Railway finds the `Dockerfile` on its own.
3. Under **Variables**, add `DISCORD_TOKEN` (and `TEST_GUILD_ID` if you want).
4. Under **Settings → Volumes**, add a volume mounted at `/app/data` so the database survives redeploys.

**Fly.io:** run `fly launch` (it detects the Dockerfile; say no to adding a database), then `fly secrets set DISCORD_TOKEN=...`, `fly volumes create bot_data --size 1`, and mount it at `/app/data` in `fly.toml`. Finish with `fly deploy`.

> Only run **one** copy of the bot at a time. Two copies with the same token would both answer every command.

---

## 📄 License

Released under the [MIT License](LICENSE).
