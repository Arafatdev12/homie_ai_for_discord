import discord
from discord.ext import commands
from discord import app_commands
import random

from Homie_AI.data_handler import load_data, save_data
from Homie_AI.api import get_groq_response

class HomieCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="vibecheck", description="A one-line, casual observation about the server's mood.")
    async def vibecheck(self, interaction: discord.Interaction):
        await interaction.response.defer()
        responses = [
            "Vibes are lookin' chill, fam. 😎",
            "Yo, the energy in here is on point! ✨",
            "Feelin' the good vibes, keep it real. 💯",
            "A little low-key today, but we still vibin'. 😌",
            "Nah, the vibes are off. Someone needs a hug. 🫂"
        ]
        await interaction.followup.send(random.choice(responses))

    @app_commands.command(name="roast", description="A harmless, playful roast of the mentioned user.")
    @app_commands.describe(user="The user to playfully roast.")
    async def roast(self, interaction: discord.Interaction, user: discord.Member):
        await interaction.response.defer()
        roasts = [
            f"Yo {user.mention}, you're so slow, you make dial-up look fast. 😂",
            f"Is {user.mention} always this... unique? Asking for a friend. 😜",
            f"Hey {user.mention}, your fashion sense is so last season, it's vintage. 💀",
            f"{user.mention}, you're the reason they invented participation trophies. 🏆",
            f"Did {user.mention} get dressed in the dark today? Just curious. 🤔"
        ]
        # Personalization: Track roasts (simple example)
        server_id = str(interaction.guild.id)
        user_id = str(user.id)
        data = load_data()
        if server_id not in data:
            data[server_id] = {"roast_history": {}}
        if user_id not in data[server_id]["roast_history"]:
            data[server_id]["roast_history"][user_id] = 0
        data[server_id]["roast_history"][user_id] += 1
        save_data(data)

        await interaction.followup.send(random.choice(roasts))

    @app_commands.command(name="8ball", description="A magic 8-ball-style response delivered with a laid-back attitude.")
    @app_commands.describe(question="The question to ask the magic 8-ball.")
    async def eightball(self, interaction: discord.Interaction, question: str):
        await interaction.response.defer()
        responses = [
            "Fo' shizzle, for sure. ✅",
            "Word. It's a definite yes. 👍",
            "Nah, fam. Not lookin' good. ❌",
            "My sources say... maybe? 🤔",
            "Can't tell ya right now, my crystal ball's on a smoke break. 🚬",
            "Outlook hazy, try again later. 🤷‍♂️",
            "You already know the answer, don't front. 😉"
        ]
        await interaction.followup.send(random.choice(responses))

    @app_commands.command(name="teach", description="Teach the bot server-specific inside jokes, memes, and facts.")
    @app_commands.describe(keyword="The keyword for the knowledge.", value="The value or explanation.")
    async def teach(self, interaction: discord.Interaction, keyword: str, value: str):
        await interaction.response.defer()
        server_id = str(interaction.guild.id)
        data = load_data()

        if server_id not in data:
            data[server_id] = {"knowledge": {}}
        
        data[server_id]["knowledge"][keyword.lower()] = value
        save_data(data)
        await interaction.followup.send(f"Aight, I got it. Learned '{keyword}' for ya. 🧠")

async def setup_commands(bot):
    await bot.add_cog(HomieCommands(bot))
    await bot.tree.sync()
    print("Slash commands synced.")