# Standard library imports
import random

# Third-party imports
import discord
from discord.ext import commands

# Local project imports
from quotelist import quotes
from commandlist import commandlist
from bottoken import BOT_TOKEN
from gameoptions import games
from championlist import champions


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
    await ctx.send(file=discord.File(__file__))
# sends source code


bot.run(BOT_TOKEN)
