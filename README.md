# Carbuncle

A dice rolling bot for general use, written in pycord and sqlalchemy, with some tiny optimizations for the FFXIV RPG

You need Poetry to edit this project.

**Invite** https://discord.com/oauth2/authorize?client_id=1578971393578639542

## Basic Usage

Use save_string to save a string. You have a slot for each stat, and extras for whatever. See them with view_string. You can use a slot in a roll the same way you can any other number. Saved strings don't work recursively. 

## Common Example Rolls

- `1d20+STR` Ability roll using the saved slot system
- `2d20k1` d20 with advantage
- `2d20l1` d20 with disadvantage

you can also change the title of the embed when making a roll

See this for more example rolls: https://github.com/kinostl/Carbuncle/blob/main/tests/test_algebra.py
