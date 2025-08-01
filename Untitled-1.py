import discord
from discord.ext import commands, tasks
import asyncio
from datetime import datetime, timedelta

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

GUILD_ID = 1274155404418355333
REQUIRED_ROLE_IDS = [914634606320443483, 914635897801170945]

@bot.event
async def on_ready():
    print(f"Logado como {bot.user.name}")

@bot.event
async def on_member_join(member):
    if member.guild.id != GUILD_ID:
        return
    
    await asyncio.sleep(10)

    guild = bot.get_guild(GUILD_ID)
    refreshed_member = guild.get_member(member.id)

    has_required_role = any(role.id in REQUIRED_ROLE_IDS for role in refreshed_member.roles)
    
    if not has_required_role:
        try:
            await member.ban(reason="Não teve o role requerido em 24 horas.")
            print(f"Baniu {member.name} for missing required role(s).")
        except Exception as e:
            print(f"Failed to ban {member.name}: {e}")


bot.run(MTQwMDkzMDY3MTE5ODg2NzU1Ng.Gtnr1O.2C9hvdDygdknMCFw1gjzTjGwsF6VyIdMDcj2F4)
