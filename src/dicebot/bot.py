import os
TOKEN = os.getenv("TOKEN", None)
if(TOKEN is None):
    print("Provide ENV variable named TOKEN with Discord API Key")
    exit(1)

import discord
from dice_db import Session, DiceString
from dice_algebra import parser, lexer
import string

bot = discord.Bot()

from sqlalchemy import select

@bot.command()
async def save_string(ctx, dice_id: discord.Option(str), dice_str: discord.Option(str)):
    if (len(dice_id) != 1) or (dice_id not in string.ascii_uppercase):
        await ctx.respond("ID must be exactly 1 capital letter.", ephemeral=True)
        return

    async with Session() as session:
        await session.merge(DiceString(
            discord_id=ctx.user.id,
            dice_id=dice_id,
            dice_str=dice_str
        ))
        await session.commit()
    await ctx.respond(f"Saved \"{dice_str}\" to slot {dice_id}", ephemeral=True)
    
@bot.command()
async def view_string(ctx, dice_id: discord.Option(str)):
    if(dice_id == "all"):
        async with Session() as session:
            diceStrs = await session.stream_scalars(select(DiceString).filter_by(discord_id = ctx.user.id))

            embed = discord.Embed(title="Your saved strings")
            async for diceStr in diceStrs:
                embed.add_field(name=diceStr.dice_id, value=diceStr.dice_str, inline=True)
            await ctx.respond(None, embed=embed, ephemeral=True)
            return

    if (len(dice_id) != 1) or (dice_id not in string.ascii_uppercase):
        await ctx.respond("ID must be exactly 1 capital letter.", ephemeral=True)
        return

    async with Session() as session:
        diceStr = await session.get(DiceString, {
            "discord_id": ctx.user.id,
            "dice_id": dice_id
        })
        if diceStr is None:
            await ctx.respond(f"Slot {dice_id} has nothing defined.", ephemeral=True)
        await ctx.respond(diceStr.dice_str, ephemeral=True)

@bot.command()
async def roll(ctx, dice_str: discord.Option(str)):
    response = dice_str
    saves = {}

    async with Session() as session:
        dice_ids = [char for char in dice_str if char.isupper()]
        for dice_id in dice_ids:
            res = await session.get(DiceString, {
                "discord_id": ctx.user.id,
                "dice_id": dice_id
            })

            if res is None:
                await ctx.respond(f"Slot {dice_id} has nothing defined. Cannot resolve Dice String.", ephemeral=True)
                return

            saves[dice_id] = res.dice_str
            dice_str = dice_str.replace(dice_id, f"({res.dice_str})")

    try:
        roll = parser.parse(lexer.lex(dice_str))
    except:
        await ctx.respond(f"Error in Dice String. Cannot resolve Dice String.\n`{response}`", ephemeral=True)
        return

    if(len(saves)>0):
        response=f"{response}, {saves}\n{roll} = {roll.eval()}"
    else:
        response=f"{roll} = {roll.eval()}"

    await ctx.respond(response)

bot.run(TOKEN)