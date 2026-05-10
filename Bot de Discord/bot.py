import discord
from funciones import gen_pass, moneda
from settings import TOKEN
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send("Hi!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith('Messi'):
        await message.channel.send('Jugador de Futbol')
    elif message.content.startswith('$password'):
        await message.channel.send(f"Esta es tu contraseña: {gen_pass(10)}")
    elif message.content.startswith("$Moneda"):
        await message.channel.send(f"Este es tu lanzamiento, callo en: {moneda()}")
    else:
        await message.channel.send(message.content)

client.run(TOKEN)
