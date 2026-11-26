# 🚀 Deploying the bot to multiple servers

This guide takes the bot from "running on my laptop for one test server" to "online 24/7 and usable in any server". Do the steps in order.

**Good news first:** the code already supports many servers. Every setting, backup, warning, XP point and tracked channel is stored per server, so one running copy of the bot serves all of them. You only need to change how it's **hosted**, how its **commands are registered**, and **who may invite it**.

---

## Contents

1. [Do I need verification? (the Stripe question)](#1-do-i-need-verification-the-stripe-question)
2. [Switch to global commands](#2-switch-to-global-commands)
3. [Let other people invite the bot](#3-let-other-people-invite-the-bot)
4. [Choose where to host it](#4-choose-where-to-host-it)
5. [Option A: Railway (easiest)](#option-a-railway-easiest)
6. [Option B: a free or cheap Linux server (VPS)](#option-b-a-free-or-cheap-linux-server-vps)
7. [Option C: a Raspberry Pi or spare computer at home](#option-c-a-raspberry-pi-or-spare-computer-at-home)
8. [Option D: Google Cloud (free tier VM)](#option-d-google-cloud-free-tier-vm)
9. [Adding the bot to a new server](#9-adding-the-bot-to-a-new-server)
10. [Updating the bot](#10-updating-the-bot)
11. [Backups](#11-backups)
12. [Checklist and troubleshooting](#12-checklist-and-troubleshooting)

---

## 1. Do I need verification? (the Stripe question)

**Not yet.** You can use the bot in up to **100 servers** without verifying anything.

| Number of servers | What Discord requires |
|---|---|
| **1 to 75** | Nothing. Everything works, including the Server Members and Message Content intents (just switch them on in the portal). |
| **75 to 100** | Still works. Discord now *lets* you apply for verification and starts reminding you. |
| **More than 100** | **Verification is required.** An unverified bot can't join a 101st server. |

What verification involves (only needed once you're near 100 servers):

- **An identity check run by Stripe.** Discord uses Stripe's ID-check service (a photo of your ID plus a selfie). As far as I know, you **don't need your own Stripe account** for this: Stripe only performs the check, and you aren't signing up for payments. If the portal sends you to Stripe, follow the link and complete the ID check. Discord's process changes from time to time, so check the portal's own instructions when you get there.
- **Privileged intents** (Server Members, Message Content) must be requested during verification, with a reason. Discord is strict about **Message Content**. If they refuse it, the edit/delete message log is the only feature that needs it, and it can be made optional.
- **A privacy policy and terms of service** link in the portal (General Information page).

**For a fun project used by you and your friends' servers, you'll likely never hit 100 servers, so you can skip verification entirely.**

---

## 2. Switch to global commands

Right now `.env` has `TEST_GUILD_ID` set, so the slash commands exist **only on your test server**. To make them work everywhere:

1. Open `.env` and **empty** the value:

   ```
   TEST_GUILD_ID=
   ```

2. Restart the bot. The log should say:

   ```
   Synced 21 global command(s) (may take up to an hour to appear)
   ```

   The first global sync can take **up to an hour** to show up in Discord. After that, new servers get the commands straight away.

3. **Remove the old test-server copies**, or your test server will show every command twice:

   ```bash
   source .venv/bin/activate
   python scripts/clear_guild_commands.py YOUR_TEST_SERVER_ID
   ```

   This only removes the server-only copies; the global commands stay.

> Want to keep testing changes privately later? Use a **second bot application** (its own token) with `TEST_GUILD_ID` set, so the bot your servers use is never interrupted.

---

## 3. Let other people invite the bot

In the [Developer Portal](https://discord.com/developers/applications), open your application.

1. **Bot** page → **Public Bot**:
   - **On**: anyone with the invite link can add it to a server they manage.
   - **Off**: only you can add it (to any server where you have Manage Server). Choose this if it's just for you and friends who give you permission.
2. **Bot** page → keep **Server Members Intent** and **Message Content Intent** on.
3. **Installation** page (makes a tidy invite link):
   - **Installation Contexts:** tick **Guild Install** only.
   - **Install Link:** choose **Discord Provided Link**.
   - **Default Install Settings → Guild Install:**
     - **Scopes:** `bot` and `applications.commands`
     - **Permissions:** Manage Server, Manage Roles, Manage Channels, View Channels, Send Messages, Send Messages in Threads, Create Public Threads, Create Private Threads, Embed Links, Attach Files, Read Message History, Add Reactions, Connect, Speak, Mute Members, Deafen Members, Move Members, Manage Nicknames, Manage Messages, Moderate Members (Timeout)
   - **Save**, then copy the **Install Link**. That's the link you share.

   Or use the long link from the README, with your Application ID filled in:

   ```
   https://discord.com/oauth2/authorize?client_id=YOUR_APPLICATION_ID&permissions=1477904034928&scope=bot+applications.commands
   ```

4. **General Information** page: add a short **Description** (it shows on the bot's profile), and optionally an app icon.

---

## 4. Choose where to host it

The bot only works while `python bot.py` is running. Your Mac sleeps, restarts and goes offline, so for real use it needs an always-on machine.

| Option | Cost | Effort | Good for |
|---|---|---|---|
| **A. Railway** | Small monthly fee after a free trial (check their pricing page) | ⭐ Easiest: no server to manage | Most people |
| **B. Linux VPS** (Oracle Cloud Free Tier, Hetzner, DigitalOcean…) | Free (Oracle) to a few $/month | ⭐⭐ A few terminal commands | Full control, cheapest long-term |
| **C. Raspberry Pi / old PC at home** | Free if you own one | ⭐⭐ Same as B | Hobby projects |
| **D. Google Cloud** (Compute Engine) | Free tier VM (card required; see notes) | ⭐⭐ Web console + a few commands | You already use GCP, or want a free US server |

Rules that apply to **every** option:

- **Run only ONE copy at a time.** Two copies with the same token both answer every command and fight over the database. **Stop the bot on your Mac** before starting it anywhere else.
- **The token is a password.** Put it in the host's secret/environment settings, never in a file you commit.
- **Keep the database.** The `data/` folder (`bot.db`) holds everything the bot remembers. Each option below keeps it safe across restarts.

---

## Option A: Railway (easiest)

1. **Stop the bot on your Mac** (only one copy may run).
2. Go to [railway.com](https://railway.com) and sign up with your GitHub account.
3. **New Project → Deploy from GitHub repo** → pick **Discord-Server-Setup-Bot**. Railway finds the `Dockerfile` and starts building.
4. Open the service → **Variables** → add:

   | Name | Value |
   |---|---|
   | `DISCORD_TOKEN` | your bot token (Developer Portal → Bot → Reset Token if you don't have it) |
   | `TEST_GUILD_ID` | leave it out (global commands) |

5. Open **Settings → Volumes** (or right-click the service → **Attach Volume**) and mount a volume at:

   ```
   /app/data
   ```

   Without a volume, the database is wiped on every redeploy and the bot forgets everything.

6. **Deploy** (or wait for the automatic one). Open **Deployments → View logs** and look for:

   ```
   Logged in as YourBot#1234 …
   ```

**Updating:** push to GitHub and Railway redeploys automatically.

---

## Option B: a free or cheap Linux server (VPS)

Any Ubuntu server works. **Oracle Cloud's Always Free tier** gives you a small server at no cost (it asks for a card to prevent abuse but doesn't charge for free-tier resources). Hetzner and DigitalOcean cost a few dollars a month.

### B1. Create the server

Create an **Ubuntu 22.04 or 24.04** server and copy its **public IP address**. During setup you'll download or paste an **SSH key**; keep it safe.

### B2. Connect to it from your Mac

```bash
ssh ubuntu@YOUR_SERVER_IP          # Oracle uses "ubuntu"; others often use "root"
```

### B3. Install Docker and Git (one time)

```bash
sudo apt update && sudo apt install -y git docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker $USER      # lets you run docker without sudo
exit                               # log out and back in for that to take effect
```

Reconnect with the same `ssh` command.

### B4. Download the bot and add your token

```bash
git clone https://github.com/abhinandmv/Discord-Server-Setup-Bot.git
cd Discord-Server-Setup-Bot
cp .env.example .env
nano .env                          # paste your token after DISCORD_TOKEN=, leave TEST_GUILD_ID empty
```

In `nano`, save with **Ctrl+O, Enter**, then exit with **Ctrl+X**.

### B5. Build and start it

**Stop the bot on your Mac first**, then:

```bash
docker build -t setup-bot .
docker run -d --name setup-bot --restart unless-stopped \
  --env-file .env -v setup-bot-data:/app/data setup-bot
docker logs -f setup-bot           # watch it log in; press Ctrl+C to stop watching
```

- `--restart unless-stopped`: it starts again by itself after crashes and server reboots.
- `-v setup-bot-data:/app/data`: the database lives in a Docker volume and survives rebuilds.

Useful commands:

| Task | Command |
|---|---|
| See the logs | `docker logs -f setup-bot` |
| Stop / start | `docker stop setup-bot` / `docker start setup-bot` |
| Is it running? | `docker ps` |

---

## Option C: a Raspberry Pi or spare computer at home

Exactly like Option B (from **B3**), on a Raspberry Pi 4/5 running Raspberry Pi OS (64-bit), or an old laptop running Ubuntu. It must stay **powered on and connected**. A Pi uses very little electricity, which makes it ideal for this.

---

## Option D: Google Cloud (free tier VM)

Google Cloud's **Always Free** tier includes one small virtual machine per month. It's located in the US, right next to Discord's servers, so the bot responds about as fast as it can.

> **Use Compute Engine, not Cloud Run, App Engine or Cloud Functions.** Those are built for web requests and shut down when idle, but the bot needs one connection to Discord that stays open all the time.

### D1. Create a project and turn on billing

1. Go to [console.cloud.google.com](https://console.cloud.google.com) and sign in with a Google account.
2. Top bar → project picker → **New Project** → name it e.g. `discord-bot` → **Create**, then select it.
3. **Billing:** Google asks for a card to create a billing account, even for the free tier. New accounts usually get a **free trial credit (typically $300 for 90 days)**.
4. **Set a budget alert now** so a surprise charge can't sneak up on you: ☰ menu → **Billing → Budgets & alerts → Create budget**, amount **$5**, and keep the email alerts ticked.

### D2. Create the virtual machine

1. ☰ menu → **Compute Engine → VM instances**. If asked, click **Enable** for the Compute Engine API (takes a minute).
2. Click **Create instance** and set **exactly** these (other choices may cost money):

   | Setting | Value |
   |---|---|
   | **Name** | `discord-bot` |
   | **Region** | `us-central1` (Iowa), `us-east1` or `us-west1`: only these are in the free tier |
   | **Zone** | any |
   | **Machine type** | Series **E2** → **e2-micro** (2 shared vCPUs, 1 GB memory) |
   | **Boot disk** → Change | **Ubuntu**, **Ubuntu 24.04 LTS** (x86/64), disk type **Standard persistent disk**, size **30 GB** |
   | **Firewall** | leave HTTP/HTTPS **unticked**: the bot needs no incoming connections |

   Watch the **monthly estimate** on the right. Google may show a price before discounts; the free tier is applied on the bill.
3. Click **Create** and wait for the green tick.

> **Costs to check after a few days** (Billing → Reports):
> - The free tier covers one e2-micro VM, a 30 GB standard disk and a small amount of outbound traffic each month in those three regions. This bot's traffic is tiny.
> - **The VM's public IP address may be billed** (Google started charging for these in 2024). Expect at most a few dollars a month. The bot needs *some* internet access to reach Discord, so keep the default external IP.
> - "Balanced" or SSD disks, other machine types and other regions are **not** free.

### D3. Open a terminal on the VM

On the **VM instances** page, click **SSH** next to `discord-bot`. A terminal opens in a browser window, with no keys or setup needed. Everything below is typed there.

### D4. Add swap memory (recommended on 1 GB)

The e2-micro has only 1 GB of memory. A small swap file stops the Docker build from running out of memory:

```bash
sudo fallocate -l 1G /swapfile && sudo chmod 600 /swapfile
sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### D5. Install Docker and Git

```bash
sudo apt update && sudo apt install -y git docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
```

Close the SSH window and click **SSH** again, so the Docker permission takes effect.

### D6. Download the bot and add your token

```bash
git clone https://github.com/abhinandmv/Discord-Server-Setup-Bot.git
cd Discord-Server-Setup-Bot
cp .env.example .env
nano .env
```

In the editor:

- paste your bot token after `DISCORD_TOKEN=`
- leave `TEST_GUILD_ID=` **empty** (global commands, see step 2)
- save with **Ctrl+O, Enter**, then exit with **Ctrl+X**

### D7. Start the bot

**Stop the bot on your Mac first**, because only one copy may run. Then:

```bash
docker build -t setup-bot .
docker run -d --name setup-bot --restart unless-stopped \
  --env-file .env -v setup-bot-data:/app/data setup-bot
docker logs -f setup-bot
```

Wait for `Logged in as …`, then press **Ctrl+C** to stop watching the logs; the bot keeps running.

- `--restart unless-stopped` brings it back after crashes and when Google restarts the VM for maintenance.
- `-v setup-bot-data:/app/data` keeps the database safe across rebuilds.

You can now close the SSH window. The bot keeps running on the VM.

### D8. Day-to-day

| Task | How |
|---|---|
| See logs | **SSH** → `docker logs -f setup-bot` |
| Update to the latest code | **SSH** → `cd Discord-Server-Setup-Bot && git pull`, then the rebuild commands in [section 10](#10-updating-the-bot) |
| Download a database backup | **SSH** → `docker cp setup-bot:/app/data/bot.db ~/bot.db`, then in the SSH window's ⚙️ menu → **Download file** → `/home/YOUR_USERNAME/bot.db` |
| Pause it (stop paying for anything) | **VM instances** → ⋮ → **Stop**. Start it again the same way; the bot restarts by itself. |

---

## 9. Adding the bot to a new server

For each server:

1. Open the **invite/install link** from step 3, pick the server, keep all permissions ticked, and click **Authorize**. You need **Manage Server** in that server.
2. **Server Settings → Roles:** drag the bot's role to the **top** (or at least above every role it should manage).
3. The **server owner** runs `/setup`. Only the owner can, by design: it can delete and rebuild channels.
4. Done. Moderators get the staff role; `/help` shows each person what they can use.

Each server is completely independent: its own setup, roles, tickets, XP, warnings, giveaways and backups. `/reset` in one server never touches another.

---

## 10. Updating the bot

When you change the code on your Mac:

1. Commit and push to GitHub.
2. Then, depending on your host:
   - **Railway:** nothing to do; it redeploys automatically.
   - **VPS / Pi / Google Cloud:**

     ```bash
     cd Discord-Server-Setup-Bot
     git pull
     docker build -t setup-bot .
     docker rm -f setup-bot
     docker run -d --name setup-bot --restart unless-stopped \
       --env-file .env -v setup-bot-data:/app/data setup-bot
     ```

     The database volume is kept, so nothing is lost.

New or changed slash commands sync automatically when the bot starts.

---

## 11. Backups

`/backup` saves channel layouts **inside** the database, so also back up the database file itself in case the server dies.

- **VPS / Pi / Google Cloud:** copy it out of the container, then download it to your Mac:

  ```bash
  docker cp setup-bot:/app/data/bot.db ~/bot-backup-$(date +%F).db
  ```

  ```bash
  # on your Mac:
  scp ubuntu@YOUR_SERVER_IP:~/bot-backup-*.db .
  ```

- **Railway:** volumes can be backed up from the volume's settings page (if your plan offers it), or temporarily run the bot locally with a copy.

To restore, stop the bot, put the file back at `/app/data/bot.db`, and start it again.

---

## 12. Checklist and troubleshooting

**Before going live**

- [ ] `TEST_GUILD_ID` is empty on the host (global commands)
- [ ] Old test-server commands removed with `scripts/clear_guild_commands.py`
- [ ] The bot is **stopped on your Mac**; only the hosted copy runs
- [ ] Token set as a secret/variable on the host, not committed
- [ ] Database volume mounted at `/app/data`
- [ ] Both privileged intents on (Developer Portal → Bot)
- [ ] Public Bot on or off as you want, and an install link ready

**Troubleshooting**

| Problem | Fix |
|---|---|
| Commands don't appear in a new server | First global sync takes up to an hour. Restart Discord (Ctrl/Cmd+R). Check the invite included `applications.commands`. |
| Every command shows **twice** on the test server | Run `python scripts/clear_guild_commands.py YOUR_TEST_SERVER_ID` once. |
| Bot replies twice / strange database errors | Two copies are running. Stop the one on your Mac (or the extra container). |
| Bot forgets everything after redeploying | No volume: mount one at `/app/data` (Railway) or use `-v setup-bot-data:/app/data` (Docker). |
| Log repeats "session has been invalidated" | A privileged intent is off. Turn on Server Members and Message Content (Developer Portal → Bot). |
| "Improper token" | The token was reset or copied wrong. Reset it in the portal and update the host's variable. |
| The bot stopped joining new servers | You reached 100 servers. Discord now requires verification (see section 1). |
| A token was accidentally shared or committed | **Reset it immediately** (Developer Portal → Bot → Reset Token) and update the host. The old token stops working. |

> **Very large bots:** past about 2,500 servers, Discord requires "sharding" (splitting the bot's connection). That's a one-line change (`commands.AutoShardedBot`), but you'll only need it if the bot becomes genuinely popular.
