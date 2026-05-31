import discord
import random
from main import gerar_simulado
from main import rodar_simulado
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Nós logamos como {bot.user}')

@bot.command()
async def simulado(ctx):
    await rodar_simulado(ctx, bot)

bot.run("AQUI VAI O TOKEN DO SEU BOT! NÃO ESPALHE O SEU TOKEN PARA NINGUÉM QUE NÃO SEJA DE CONFIANÇA")
