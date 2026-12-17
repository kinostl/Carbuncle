import os
TOKEN = os.getenv("TOKEN", None)
if(TOKEN is None):
    print("Provide ENV variable named TOKEN with Discord API Key")
    exit(1)

import discord
from dice_db import Session, DiceString
from dice_algebra import parser, lexer
from mahjong_tiles import get_hand
from slot_machine import SlotMachine
from chocobo_racing import get_race, print_race, Race
from roulette import Chara, Color, Table, Slot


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
        total_roll = "\n".join([f"{i}. {x}" for i, x in enumerate(roll_totals, 1)])
        total_eval = "\n".join([f"{i}. **{x.eval()}**" for i, x in enumerate(roll_totals, 1)])

    embed.add_field(name="Roll", value=total_roll)
    embed.add_field(name="Total", value=total_eval)

    await ctx.respond(embed=embed)

@bot.command(description="Returns a valid winning Mahjong hand")
async def mahjong(ctx):
    hand = get_hand()
    hand = [x.tile for x in hand]
    hand = " ".join(hand)
    await ctx.respond(f"# {hand}")

@bot.command(description="Slot machine! Place your bet and see if something lines up.")
async def slots(ctx, coins: discord.Option(int, choices=[1,2,3])):
    slots = SlotMachine()
    score = slots.getScore(coins)
    pot = slots.getScore(3)
    resp = f"{slots.getDisplay(coins)}\n\n**Reward:** {score}"
    if(pot > score):
        resp = f"{resp}\n-# If you spent 3 Coins, you could have won {pot} instead!"
    await ctx.respond(resp)

@bot.command(description="Rolls 6 times, 12 slots. Balls stay. Multiplier based on possible spots (1=12,2=6,3=4,4=3).")
async def roulette(ctx, coins: discord.Option(int, choices=[1,2,3]), color: discord.Option(Color, required=False)=None, chara: discord.Option(Chara, required=False)=None):
    if(chara is None and color is None):
        await ctx.respond(f"Must define color (4 slots), character (3 slots), or both (1 slot).", ephemeral=True)
        return
    
    table = Table.from_template()
    target = Slot(
        chara=chara,
        color=color
    )

    total = 0
    for x in range(6):
        score = table.gamble(coins, target)
        if(score < 0):
            score = 0
        total = total + score

    resp=f"{table.display()}\n**Reward** {total} coins."
    await ctx.respond(resp)

@bot.command(description="Chocobo Racing! May optionally place one bet on one bird.")
async def racing(ctx, coins: discord.Option(int, choices=range(1,4), required=False)=0, bird: discord.Option(int, choices=range(1,12), required=False)=0):
    if(coins > 0 and bird < 1):
        await ctx.respond("You need to choose a bird when you define a bet.", ephemeral=True)
        return
    if(bird > 0 and coins < 1):
        await ctx.respond("You need to define a bet when you choose a bird.", ephemeral=True)
        return

    race: Race = get_race()
    resp = ["```",print_race(race),"```"]

    if(coins > 0 and bird > 0):
        winner = race.winners[0]
        second = race.winners[1]
        winnings = 0

        if(winner.id == bird):
            winnings = coins * winner.payout
        if(second.id == bird):
            winnings = int(coins * (second.payout / 2))
        for scratch in race.scratches:
            if(scratch.id == bird):
                winnings = coins
                break

        resp.append("")
        resp.append(f"Your Bird: Bird #{bird}")
        resp.append(f"Total Winnings: {winnings} MGP")

    resp = "\n".join(resp)
    await ctx.respond(resp)

print("Starting Bot.")
bot.run(TOKEN)
print("Done.")
