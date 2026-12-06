from dicebot import bot
import pytest


@pytest.mark.asyncio
async def test_hello():
    ctx={}
    res = await bot.hello(ctx)
    assert res