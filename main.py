import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="+", intents=intents)

user_data = {}

@bot.event
async def on_ready():
    print(f"🤖 {bot.user.name} está online!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    author_id = str(message.author.id)
    user_data[author_id] = user_data.get(author_id, 0) + 10

    xp = user_data[author_id]

    if xp % 100 == 0:
        await message.channel.send(f"🎉 Parabéns {message.author.mention}, você atingiu {xp} XP!")

    await bot.process_commands(message)

@bot.command()
async def level(ctx):
    author_id = str(ctx.author.id)
    xp = user_data.get(author_id, 0)
    await ctx.send(f"📊 {ctx.author.name}, você tem {xp} XP!")

bot.run(os.getenv("TOKEN"))