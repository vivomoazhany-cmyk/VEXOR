import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"VEXOR is online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if bot.user in message.mentions:
        await message.reply(
            f"أهلاً {message.author.mention}! أنا VEXOR ⚡\n"
            "مستعد أساعدك. قولي محتاج إيه؟"
        )

    await bot.process_commands(message)

@bot.command()
async def vexor(ctx):
    await ctx.send("أنا VEXOR ⚡ موجود وجاهز!")

bot.run(os.environ["DISCORD_TOKEN"])
