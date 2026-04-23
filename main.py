import discord
from discord.ext import commands
from discord.ui import Button, View
import os

# إعدادات البوت
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'البوت شغال باسم: {bot.user}')

@bot.command()
async def setup(ctx):
    embed = discord.Embed(
        title="نظام التذاكر | KSA Support", 
        description="اضغط على الزر بالأسفل لفتح تذكرة جديدة", 
        color=discord.Color.green()
    )
    
    button = Button(label="فتح تكت 🎫", style=discord.ButtonStyle.green, custom_id="open_ticket")
    
    async def button_callback(interaction):
        guild = interaction.guild
        # منع الجميع ورؤية صاحب التكت والبوت فقط
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        channel = await guild.create_text_channel(f'ticket-{interaction.user.name}', overwrites=overwrites)
        await interaction.response.send_message(f"تم فتح التذكرة بنجاح: {channel.mention}", ephemeral=True)
        await channel.send(f"مرحباً {interaction.user.mention}\nكيف يمكننا مساعدتك؟")

    button.callback = button_callback
    view = View()
    view.add_item(button)
    await ctx.send(embed=embed, view=view)

# تشغيل البوت بالتوكن اللي بنحطه في Render
bot.run(os.getenv('DISCORD_TOKEN'))
