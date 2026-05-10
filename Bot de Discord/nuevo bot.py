import discord
import random
import os
import requests
from funciones import *
from discord.ext import commands
from settings import TOKEN

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
    
@bot.command()
async def suma(ctx, num1:float,num2:float):
    resultado = num1 + num2
    await ctx.send(f"La suma de {num1} + {num2} es: {resultado}")

@bot.command()
async def resta(ctx, num1:float,num2:float):
    resultado = num1 - num2
    await ctx.send(f"La resta de {num1} - {num2} es: {resultado}")

@bot.command()
async def multiplicacion(ctx, num1:float,num2:float):
    resultado = num1 * num2
    await ctx.send(f"La multiplicacion de {num1} * {num2} es: {resultado}")

@bot.command()
async def division(ctx, num1:float,num2:float):
    resultado = num1 / num2
    await ctx.send(f"La division de {num1} / {num2} es: {resultado}")

@bot.command()
async def contraseña(ctx, longitud:int):
    resultado = gen_pass(longitud)
    await ctx.send(f"Tu contraseña es: {resultado}")

@bot.command()
async def meme(ctx):
    with open("imagenes/meme1.jpeg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def memes(ctx):
    lista_memes = os.listdir("imagenes")
    with open(f"imagenes/{random.choice(lista_memes)}", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file = picture)

@bot.command()
async def animales(ctx):
    lista_animales = os.listdir("Animales")
    with open(f"Animales/{random.choice(lista_animales)}", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file = picture)

def get_duck_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('dog')
async def dog(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def gases_efecto_invernadero(ctx):
    await ctx.send('Los gases del efecto invernadero son componentes gaseosos de la atmósfera —naturales y antropogénicos— que absorben y emiten radiación infrarroja')
    await ctx.send('Estos gases actúan como una manta que atrapa el calor del sol cerca de la superficie terrestre, manteniendo una temperatura promedio apta para la vida (15 °C)')
    await ctx.send('Algunos ejemplos de estos gases son: Dióxido de carbono, Metano, óxido nitroso, entre otros')
    await ctx.send('desafortunadamente las actividades humanas han dañado a esta manta, la cual como consecuencia ha provocado el calentamiento global, teniendo un aumento de temeperatura considerable')
    await ctx.send('Algunas soluciones son las siguientes: Reforestacion, las 3 r; reducir, reciclar y reutilizar. Utilizar transporte electrico, etc.')
    with open("imagenes2/Medio ambiente.jpg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)


bot.run(TOKEN)