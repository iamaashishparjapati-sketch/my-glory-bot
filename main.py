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

# Real Database (Shuruat me khali rahega, aap !gadd se players jodte jayenge)
guild_glory_data = {}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    print("Guild Glory Bot is fully functional with Add/Minus features!")

@bot.command(name="gtop")
async def top_glory(ctx):
    """Top members ki leaderboard dekhne ke liye"""
    if not guild_glory_data:
        await ctx.send("🏆 **Guild Leaderboard abhi khali hai!** Pehle `!gadd [Name] [Points]` se players jodein.")
        return
        
    sorted_glory = sorted(guild_glory_data.items(), key=lambda x: x[1], reverse=True)
    leaderboard = "🏆 **Guild Glory Leaderboard** 🏆\n"
    for index, (player, points) in enumerate(sorted_glory, start=1):
        leaderboard += f"{index}. **{player}** — {points} Points\n"
    await ctx.send(leaderboard)

@bot.command(name="gadd")
async def add_glory(ctx, member: str = None, points: int = None):
    """Points add karne ke liye: !gadd Ashish 500"""
    if not member or points is None:
        await ctx.send("❌ Sahi tarika: `!gadd [Player_Name] [Points]`")
        return
    
    guild_glory_data[member] = guild_glory_data.get(member, 0) + points
    await ctx.send(f"✅ **{member}** ko **+{points} Glory Points** mile. Ab total: **{guild_glory_data[member]}**.")

@bot.command(name="gminus")
async def minus_glory(ctx, member: str = None, points: int = None):
    """Points minus karne ke liye: !gminus Ashish 200"""
    if not member or points is None:
        await ctx.send("❌ Sahi tarika: `!gminus [Player_Name] [Points]`")
        return
        
    if member not in guild_glory_data:
        await ctx.send(f"❌ Player '{member}' leaderboard me nahi hai.")
        return
        
    guild_glory_data[member] = max(0, guild_glory_data[member] - points)
    await ctx.send(f"📉 **{member}** ke **-{points} Glory Points** kam kiye gae. Ab total: **{guild_glory_data[member]}**.")

keep_alive()
bot.run(os.environ['DISCORD_TOKEN'])

