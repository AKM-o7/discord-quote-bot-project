# Standard library imports
import random
from datetime import timedelta
import json
from zoneinfo import ZoneInfo
import datetime
from pathlib import Path


# Third-party imports
import discord
from discord.ext import commands, tasks


# Local project imports
from quotelist import quotes
from commandlist import commandlist
from bottoken import BOT_TOKEN
from gameoptions import games
from championlist import champions
from giflist import gifs
from gamblelist import prize


birthday_file = Path("birthdays.json")
timezone = ZoneInfo("America/Chicago")
birthday_time = datetime.time(hour=0, minute=0, tzinfo=timezone)


bot = commands.Bot(command_prefix="!", intents=discord.Intents.all(), help_command=None)


@bot.event
async def on_guild_join(guild):
    print("Hello!, Type !help for a list of commands")
# message on server join


@bot.command()
async def quote(ctx):
    await ctx.send(random.choice(quotes))
# sends random quote from imported quote list


@bot.command()
async def champ(ctx):
    await ctx.send(random.choice(champions))
# suggests a random champion for league


@bot.command()
async def help(ctx):
    await ctx.send(commandlist)
# sends a list of commands


@bot.command()
async def game(ctx):
    await ctx.send(random.choice(games))
# suggests a random game


@bot.command()
async def sourcecode(ctx):
    await ctx.send("https://github.com/AKM-o7/discord-quote-bot-project")
# sends source code


@bot.command()
async def gamepoll(ctx):
    poll = discord.Poll(
        question="What game should we play?",
        duration=timedelta(hours=1),
        multiple=False,
    )
    for picked_game in random.sample(games, 3):
        poll.add_answer(text=picked_game)

    await ctx.send(poll=poll)
    

@bot.command()
async def gamble(ctx):
    await ctx.send(random.choice(prize))
# either sends cute animals or gay porn


@bot.command()
async def gif(ctx):
    await ctx.send(random.choice(gifs))
# sends a random gif


def load_data():
    if birthday_file.exists():
        return json.loads(birthday_file.read_text())
    return {}
# makes sure birthday file exists locally, otherwise creates one


def save_data(data):
    birthday_file.write_text(json.dumps(data, indent=2))


@bot.command()
async def birthday(ctx, month: int = None, day: int = None):
    if month is None or day is None:
        await ctx.send(f"Try !birthday (month day)")
        return

    data = load_data()

    data[str(ctx.author.id)] = {
        "month": month,
        "day": day,
        "channel": ctx.channel.id
    }
    save_data(data)

    await ctx.send(f"Your birthday is saved as {month}/{day}")


@tasks.loop(time=birthday_time)
async def check_birthdays():
    today = datetime.datetime.now(timezone)
    data = load_data()

    for user_id, birthday in data.items():
        if birthday["month"] == today.month and birthday["day"] == today.day:
            channel = bot.get_channel(birthday.get("channel"))

            if channel is not None:
                await channel.send(f"Happy birthday, <@{user_id}>!")


@bot.event
async def on_ready():
    if not check_birthdays.is_running():
        check_birthdays.start()

    print(f"Logged in as {bot.user}")

bot.run(BOT_TOKEN)
