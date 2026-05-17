import discord
from discord.ext import commands, tasks
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="+", intents=intents)

# ID do canal do vouch automático
CANAL_ID = 1504650895671955486

nomes = [
    "Fraga", "visionario", "GOD_KAIOX", "ruan", "Brenox",
    "Alan", "Neco", "bah", "moc", "77",
    "Juliana", "cix", "ultimate", "quebe", "Estevao",
    "Lynyk", "Pedro", "Kauan", "Gui", "Mika",
    "Shadow", "Lotus", "Dragon", "Rafael", "Victor",
    "Lukinha", "Sasuke", "Narutin", "Gustavo", "Killer",
    "Frost", "Dark", "Ghost", "Ryann", "Pablo",
    "Tsunami", "Kauazin", "Skull", "Hazin", "Matheus",
    "Felp", "Tiozinn", "Riquinho", "Eclipse", "Joazin",
    "Brunin", "Carlos", "Lipe", "Gabe", "Davi",
    "Natan", "Mush", "Kyr", "Mikael", "Vortex",
    "Sniper", "Raze", "Venom", "Titan", "Rafa",
    "Leo", "Jota", "King", "Zero", "Pekka",
    "Luan", "Kadu", "Mendes", "Nicolas", "Ruanzin",
    "Dagger", "Docker", "Mestre", "Lorenzo", "Marlon",
    "Guilherme", "Morcego", "Pinguim", "Trem", "Foguete",
    "Biel", "Cauan", "Rick", "Loki", "Mago",
    "Akira", "Yuri", "Santi", "Mikazin", "Demon",
    "Maluco", "Ninja", "Bolt", "Kakashi", "Jhow",
    "Wesley", "Arthur", "Cris", "Playboy", "Fael"
]

@bot.event
async def on_ready():
    print(f"Bot ligado como {bot.user}")
    vouch_auto.start()

def criar_embed():

    valor = "5,00"

    p1 = random.choice(nomes)
    p2 = random.choice(nomes)

    while p1 == p2:
        p2 = random.choice(nomes)

    embed = discord.Embed(
        title="💸 ── Troca de PIX completa. (Automático)",
        description="Uma troca de pix automática aconteceu, informações abaixo:",
        color=0x8A2BE2
    )

    embed.add_field(
        name="💲 Valor:",
        value=f"`R$ {valor}`",
        inline=False
    )

    embed.add_field(
        name="👥 Participantes:",
        value=f"@{p1} e @{p2}",
        inline=False
    )

    embed.add_field(
        name="🕒 Horário:",
        value=f"<t:{int(discord.utils.utcnow().timestamp())}:f>",
        inline=False
    )

    return embed

@bot.command()
async def vouch(ctx, quantidade: int = 1):

    quantidade = max(1, quantidade)

    for _ in range(quantidade):
        await ctx.send(embed=criar_embed())

@tasks.loop(minutes=3)
async def vouch_auto():

    canal = bot.get_channel(CANAL_ID)

    if canal:
        await canal.send(embed=criar_embed())

bot.run(os.getenv("TOKEN"))