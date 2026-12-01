import discord
from discord.ext import commands, tasks
import random
from datetime import datetime
import sys

defaultEmbedColor=discord.Color(0xb253d6)
green = discord.Color(0x00FF00)
red = discord.Color(0xFF0000)
checkmark = ":white_check_mark:"
xmark = ":x:"
twitch_link = "https://www.twitch.tv/xrj0"

if sys.platform == "win32":
     themeDir = 'R:\\Projects\\Atlas\\files\\themes\\'

if sys.platform.startswith("linux"):
     themeDir = '/home/captain/projects/atl/Atlas/files/themes/'

# Set status of the bot, using a RNG and a match/case
async def setStatus(self):
    choice = random.randint(1,3)
    with open(f"{themeDir}theme.txt", "r", encoding="utf-8") as file:
         content = file.read()

    if content == "default":
        match choice:
            case 1:
                await self.bot.change_presence(activity=discord.Game(name="Playing with the stars."))
            case 2:
                await self.bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name="Listening to the wind."))
            case 3:
                await self.bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Watching over all."))
    
    if content == "winter":
        match choice:
            case 1:
                await self.bot.change_presence(activity=discord.Game(name="Playing with my new toys!"))
            case 2:
                await self.bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name="Listening to carols!"))
            case 3:
                await self.bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Watching the snow fall!"))
    
    return


class Profile(commands.Cog):
    description="Messes with Atlas' internal profile settings"
    def __init__(self,bot):
        self.bot = bot
        # self.changeStatus.start()

    # Print code here
    @commands.command(name="theme", help="Changes the theme of the server")
    async def theme(self, ctx, theme=None):
        # Only RJ can execute
        if ctx.author.id != 248440677350899712:
            return

        theme = theme.lower()
        
        if theme == "default":
            with open(f"{themeDir}theme.txt", "w", encoding="utf-8") as file:
                     file.write("default")
            with open(f'{themeDir}{theme}/banner.gif', 'rb') as bannerFile:
                 bannerBytes = bannerFile.read()
                 bannerFile.close()
            with open(f'{themeDir}{theme}/icon.gif', 'rb') as iconFile:
                 iconBytes = iconFile.read()
                 iconFile.close()
            with open(f'{themeDir}{theme}/pfp.jpg', 'rb') as pfpFile:
                 pfpBytes = pfpFile.read()
                 pfpFile.close()

            await ctx.guild.edit(banner=bannerBytes)
            await ctx.guild.edit(icon=iconBytes)
            await self.bot.user.edit(avatar=pfpBytes)
            await self.bot.banner.edit(banner=bannerBytes)

        if theme == "winter":
            with open(f"{themeDir}theme.txt", "w", encoding="utf-8") as file:
                     file.write("winter")
                     file.close()
            with open(f'{themeDir}{theme}/winterbanner.jpg', 'rb') as bannerFile:
                bannerBytes = bannerFile.read()
                bannerFile.close()
            with open(f'{themeDir}{theme}/wintericon.gif', 'rb') as iconFile:
                iconBytes = iconFile.read()
                iconFile.close()
            with open(f'{themeDir}{theme}/winterpfp.jpg', 'rb') as pfpFile:
                pfpBytes = pfpFile.read()
                pfpFile.close()
            
            await ctx.guild.edit(banner=bannerBytes)
            await ctx.guild.edit(icon=iconBytes)
            await self.bot.user.edit(avatar=pfpBytes)
            await self.bot.banner.edit(banner=bannerBytes)

        await setStatus(self)

    @commands.command(name="change")
    async def change(self, ctx):
        # Only RJ can execute
        if ctx.author.id != 248440677350899712:
             return
        await setStatus(self)

        
    # TODO - Run setStatus at the top of every hour
    @tasks.loop(hours=1.0)
    async def changeStatus(self):
        await setStatus(self)

async def setup(bot):
	await bot.add_cog(Profile(bot))
