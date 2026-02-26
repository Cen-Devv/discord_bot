import discord
from discord.ext import commands
from discord import ui
import config


class CloseTicketView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @ui.button(
        label="🔒 Fechar Ticket",
        style=discord.ButtonStyle.danger,
        custom_id="close_ticket_button"
    )
    async def close_ticket(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_message("Encerrando ticket...", ephemeral=True)
        await interaction.channel.delete()


class OpenTicketView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @ui.button(
        label="🎫 Abrir Ticket",
        style=discord.ButtonStyle.success,
        custom_id="open_ticket_button"
    )
    async def open_ticket(self, interaction: discord.Interaction, button: ui.Button):

        guild = interaction.guild
        user = interaction.user

        category = discord.utils.get(guild.categories, name=config.TICKET_CATEGORY_NAME)
        if not category:
            category = await guild.create_category(config.TICKET_CATEGORY_NAME)

        channel_name = f"ticket-{user.name}".lower().replace(" ", "-")

        if discord.utils.get(guild.text_channels, name=channel_name):
            await interaction.response.send_message(
                "Você já possui um ticket aberto.",
                ephemeral=True
            )
            return

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
            guild.get_role(config.SUPPORT_ROLE_ID):
                discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }

        channel = await guild.create_text_channel(
            name=channel_name,
            category=category,
            overwrites=overwrites
        )

        embed = discord.Embed(
            title="📩 Atendimento Iniciado",
            description=(
                f"{user.mention} Por favor prove que você é warden por meio da foto do seu painel no jogo \n\n"
                "E por fim marque um recrutador \n"
                "Agradecemos sua paciencia"
            ),
            color=discord.Color.blurple()
        )

        embed.set_footer(text="Sistema de Tickets")

        await channel.send(embed=embed, view=CloseTicketView())

        await interaction.response.send_message(
            f"Ticket criado: {channel.mention}",
            ephemeral=True
        )


class TicketSystem(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        channel = self.bot.get_channel(config.PANEL_CHANNEL_ID)
        if not channel:
            return

        embed = discord.Embed(
            title="🎖 Central de Recrutamento",
            description=(
                "━━━━━━━━━━━━━━━━━━\n"
        "ㅤㅤㅤㅤ🦅 **ALISTAMENTO ABUTRES** ㅤㅤㅤㅤ\n\n"
        "ㅤSeja bem-vindo(a) ao nosso regimento!ㅤ\n"
        "ㅤPara ingressar oficialmente, siga o processoㅤ\n"
        "ㅤclicando no botão abaixo.ㅤ\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "ㅤ**📌 ETAPA 1: ALINHAMENTOS**ㅤ\n"
        "ㅤUm ticket será gerado para confirmação.ㅤ\n"
        "ㅤApós validar, você receberá o cargo de WARDEN.ㅤ\n\n"
        "ㅤ**🎙️ ETAPA 2: ENTREVISTA**ㅤ\n"
        "ㅤUm oficial apresentará as regras do regimento.ㅤ\n"
        "ㅤConcluída a fase, você será promovido(a) a RECRUTA.ㅤ\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "ㅤ🛑 Bot ativo das 14:30 às 23:00 (temporário)ㅤ\n"
        "━━━━━━━━━━━━━━━━━━"
            ),
            color=discord.Color.dark_blue()
        )

        embed.set_footer(text="Organização • Disciplina • Eficiência")
        file = discord.File(r"C:\Users\lhdua\OneDrive\foxhole_bot\ticket-bot\alistamento.png", filename="alistamento.png")
        embed.set_image(url="attachment://alistamento.png")
        await channel.purge(limit=5)
        await channel.send(embed=embed, view=OpenTicketView(), file=file)
        print("Painel de tickets enviado com sucesso.")