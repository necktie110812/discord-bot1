import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")

# 🎯 채널별 설정
CHANNEL_SETTINGS = {
    1436609131594256436: {  # 채널 1 ID
        "thread_name": "{author}의 클립 댓글",
        "message": "이 클립의 댓글은 여기에 작성해주세요!"
    },
    1436612356451991584: {  # 채널 2 ID
        "thread_name": "{author}의 팀 채팅",
        "message": "팀 채팅은 여기서 해주세요!"
    }
}

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # 🎯 설정된 채널이 아니면 무시
    if message.channel.id not in CHANNEL_SETTINGS:
        return

    settings = CHANNEL_SETTINGS[message.channel.id]

    try:
        thread = await message.create_thread(
            name=settings["thread_name"].format(author=message.author.name),
            auto_archive_duration=10080
        )

        await thread.send(settings["message"])

    except Exception as e:
        print(e)

    await bot.process_commands(message)

bot.run(TOKEN)
