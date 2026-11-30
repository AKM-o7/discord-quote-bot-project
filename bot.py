# Standard library imports
import random
from datetime import timedelta

# Third-party imports
import discord
from discord.ext import commands

# Local project imports
from quotelist import quotes
from commandlist import commandlist
from bottoken import BOT_TOKEN
from gameoptions import games
from championlist import champions
from giflist import gifs
from gamblelist import prize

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

bot.run(BOT_TOKEN)
