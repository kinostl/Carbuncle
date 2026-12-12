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

allowed_string_ids = ["STR","DEX","VIT","INT","MND"] + list("ABCXYZ")
allowed_string_ids_with_all = ["all"] + allowed_string_ids

@bot.command(description="Assigns Dice Algebra to a Slot. When a Slot is used in a roll, it value will be put in parenthesis.")
async def save_string(ctx, slot: discord.Option(str, choices=allowed_string_ids), value: discord.Option(str)):
    async with Session() as session:
        await session.merge(DiceString(
            discord_id=ctx.user.id,
            dice_id=slot,
            dice_str=value
        ))
        await session.commit()
    await ctx.respond(f"Saved \"{value}\" to slot {slot}", ephemeral=True)
    
@bot.command(description="View a Slot's value. Use `all` to view all in one embed.")
async def view_string(ctx, slot: discord.Option(str, choices=allowed_string_ids_with_all)):
    if(slot == "all"):
        async with Session() as session:
            diceStrs = await session.stream_scalars(select(DiceString).filter_by(discord_id = ctx.user.id))

            embed = discord.Embed(title="Your saved strings")
            async for diceStr in diceStrs:
                embed.add_field(name=diceStr.dice_id, value=diceStr.dice_str, inline=True)
            await ctx.respond(embed=embed, ephemeral=True)
            return

    async with Session() as session:
        diceStr = await session.get(DiceString, {
            "discord_id": ctx.user.id,
            "dice_id": slot
        })
        if diceStr is None:
            await ctx.respond(f"Slot {slot} has nothing defined.", ephemeral=True)
            return

        await ctx.respond(diceStr.dice_str, ephemeral=True)

@bot.command(description="Rolls dice using the Dice Algebra notation.")
async def roll(ctx, roll: discord.Option(str, description="The dice algebra you wish to roll"), amount: discord.Option(int, required=False, default=1, description="How many times to roll the dice"), title: discord.Option(str, required=False, description="Replace the 'Results' title with something else.")):
    response = roll
    if title is None:
        title = "Results"
    embed = discord.Embed(title=title)

    async with Session() as session:
        for slot in allowed_string_ids:
            if slot in roll:
                res = await session.get(DiceString, {
                    "discord_id": ctx.user.id,
                    "dice_id": slot
                })

                if res is None:
                    await ctx.respond(f"Slot {slot} has nothing defined. Cannot resolve Dice String.", ephemeral=True)
                    return

                embed.add_field(name=slot, value=res.dice_str, inline=True)

                roll = roll.replace(slot, f"({res.dice_str})")

    try:
        roll_totals = []
        r_x = range(amount)
        for x in r_x:
            roll_totals.append(parser.parse(lexer.lex(roll)))
    except:
        await ctx.respond(f"Error in Dice String. Cannot resolve Dice String.\nInput: `{roll}`\n`Slots Converted: {response}`", ephemeral=True)
        return

    if amount < 2:
        total_roll = roll_totals[0]
        total_eval = roll_totals[0].eval()
    else:
        total_roll = "\n".join([f"{i}. **{x}**" for i, x in enumerate(roll_totals, 1)])
        total_eval = "\n".join([f"{i}. {x.eval()}" for i, x in enumerate(roll_totals, 1)])

    embed.add_field(name="Roll", value=total_roll)
    embed.add_field(name="Total", value=total_eval)

    await ctx.respond(embed=embed)

print("Starting Bot.")
bot.run(TOKEN)
print("Done.")
