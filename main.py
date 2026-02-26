import discord
from discord.ext import commands
import config
import tickets

intents = discord.Intents.default()
intents.members = True

class Bot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.add_cog(tickets.TicketSystem(self))

    async def on_ready(self):
        print(f"Bot online como {self.user}")

bot = Bot()
bot.run(config.TOKEN)