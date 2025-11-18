import discord
from discord import app_commands
from discord.ext import commands

import truthordare 
import random 

class TruthOrDare(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="truth", description ="Get a truth question")
    async def truth(self, interaction: discord.Interaction):
        await interaction.response.defer()
        rating = random.choice(["PG13", "PG"])
        question = truthordare.truth(rating)
        embed = discord.Embed(
            title="Truth",
            description= question["question"],
            color=discord.Color.blue(),
        )
        await interaction.followup.send(embed=embed)

    @app_commands.command(name="dare", description ="Feeling up to a dare?")
    async def dare(self, interaction: discord.Interaction):
        await interaction.response.defer()
        rating = random.choice(["PG13", "PG"])
        question = truthordare.dare(rating)
        embed = discord.Embed(
            title="Dare",
            description= question["question"],
            color=discord.Color.red(),
        )
        await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(TruthOrDare(bot)) 