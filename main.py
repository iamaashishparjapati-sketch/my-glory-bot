import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot is online!"

def run_web():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

guild_glory_data = {"Player1": 1500, "Player2": 1200}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    print("Guild Glory Bot is fully functional!")

@bot.command(name="gtop")
async def top_glory(ctx):
    await ctx.send("🏆 **Guild Glory Leaderboard** 🏆\n1. Player1 - 1500\n2. Player2 - 1200")

keep_alive()
bot.run(os.environ['DISCORD_TOKEN'])
