import discord
from discord.ext import commands
from random import randint, choice
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found")

intents = discord.Intents.default()

bot = discord.Bot(
    intents=intents,
    debug_guilds=[726805880724652122]  
)

def create_embed(title, description, color=None):
    if color is None:
        color = discord.Color.random() 
    embed = discord.Embed(title=title, description=description, color=color)
    return embed

@bot.event
async def on_ready():
    print(f"{bot.user} is online! ✅")

@bot.slash_command(description="Say hello")
async def hello(ctx):
    embed = create_embed("Hello! 👋", "Hey there! How's it going?")
    await ctx.respond(embed=embed)

@bot.slash_command(description="Random number between 1 and 10")
async def random(ctx):
    number = randint(1, 10)
    embed = create_embed("Random Number 🎲", f"You got **{number}**!")
    await ctx.respond(embed=embed)

@bot.slash_command(description="Roll a dice with custom range")
async def roll(ctx, min: int = 1, max: int = 6):
    if min > max:
        embed = create_embed("⚠️ Error", "Min cannot be greater than Max!", discord.Color.red())
        await ctx.respond(embed=embed)
        return

    rolling_msg = await ctx.respond("Rolling the dice... 🎲🎲🎲")
    await asyncio.sleep(1.5)
    number = randint(min, max)
    dice_faces = ["🎲", "🎯", "⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
    face = choice(dice_faces)
    embed = create_embed("Dice Rolled 🎲", f"You rolled: {face} **{number}**")
    await ctx.edit_response(embed=embed)

@bot.slash_command(description="Check bot latency")
async def ping(ctx):
    embed = create_embed("🏓 Pong!", f"Latency: **{round(bot.latency*1000)}ms**")
    await ctx.respond(embed=embed)

quotes = [
    "Believe in yourself! 💪",
    "Keep going, no matter what. 🌟",
    "Mistakes are proof that you are trying. ✅",
    "Be the reason someone smiles today. 😄",
    "Stay positive, work hard, make it happen!"
]

@bot.slash_command(description="Get a random motivational quote")
async def quote(ctx):
    text = choice(quotes)
    embed = create_embed("💡 Quote of the Moment", f"“{text}”")
    await ctx.respond(embed=embed)

@bot.slash_command(description="Bot information")
async def info(ctx):
    embed = discord.Embed(
        title="Bot Info 🤖",
        description="This is a pro-style Pycord bot with slash commands and mini games!",
        color=discord.Color.blurple()
    )
    embed.add_field(name="Developer", value="Dhrumit", inline=True)
    embed.add_field(
        name="Commands",
        value="`/hello, /random, /roll, /ping, /quote, /info, /rps`",
        inline=False
    )
    embed.set_footer(text="Made with ❤️ by Dhrumit")
    await ctx.respond(embed=embed)

@bot.slash_command(description="Play Rock-Paper-Scissors")
async def rps(ctx, choice_: str):
    choice_ = choice_.lower()
    options = ["rock", "paper", "scissors"]
    if choice_ not in options:
        embed = create_embed("⚠️ Error", "Choose rock, paper, or scissors!", discord.Color.red())
        await ctx.respond(embed=embed)
        return

    bot_choice = choice(options)
    result = ""
    emoji = ""

    if choice_ == bot_choice:
        result = "It's a tie!"
        emoji = "🤝"
    elif (choice_ == "rock" and bot_choice == "scissors") or \
         (choice_ == "paper" and bot_choice == "rock") or \
         (choice_ == "scissors" and bot_choice == "paper"):
        result = "You win!"
        emoji = "🎉"
    else:
        result = "You lose!"
        emoji = "😢"

    embed = create_embed(
        "Rock-Paper-Scissors ✂️",
        f"You chose **{choice_}**, I chose **{bot_choice}**.\n{emoji} {result}"
    )
    await ctx.respond(embed=embed)

bot.run(TOKEN)
