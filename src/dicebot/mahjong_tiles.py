import random
from dataclasses import dataclass

@dataclass
class MahjongTile():
    id: int
    value: int
    suit: str
    tile: str



class MahjongTiles():
    numbers = [
        -1, -1, -1, -1, # WIND
        -1, -1, -1, # DRAGON
        1,2,3,4,5,6,7,8,9, # CHARACTERS
        1,2,3,4,5,6,7,8,9, # BAMBOO
        1,2,3,4,5,6,7,8,9, # CIRCLE
    ]

    types = [
        "WIND", "WIND", "WIND", "WIND",
        "DRAGON", "DRAGON", "DRAGON", "CHARACTER",
        "CHARACTER", "CHARACTER", "CHARACTER", "CHARACTER", "CHARACTER", "CHARACTER", "CHARACTER", "CHARACTER",
        "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO", "BAMBOO",
        "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE", "CIRCLE",
    ]

    tiles = [
        "🀀", # MAHJONG TILE EAST WIND
        "🀁", # MAHJONG TILE SOUTH WIND
        "🀂", # MAHJONG TILE WEST WIND
        "🀃", # MAHJONG TILE NORTH WIND
        "🀄", # MAHJONG TILE RED DRAGON
        "🀅", # MAHJONG TILE GREEN DRAGON
        "🀆", # MAHJONG TILE WHITE DRAGON
        "🀇", # MAHJONG TILE ONE OF CHARACTERS
        "🀈", # MAHJONG TILE TWO OF CHARACTERS
        "🀉", # MAHJONG TILE THREE OF CHARACTERS
        "🀊", # MAHJONG TILE FOUR OF CHARACTERS
        "🀋", # MAHJONG TILE FIVE OF CHARACTERS
        "🀌", # MAHJONG TILE SIX OF CHARACTERS
        "🀍", # MAHJONG TILE SEVEN OF CHARACTERS
        "🀎", # MAHJONG TILE EIGHT OF CHARACTERS
        "🀏", # MAHJONG TILE NINE OF CHARACTERS
        "🀐", # MAHJONG TILE ONE OF BAMBOOS
        "🀑", # MAHJONG TILE TWO OF BAMBOOS
        "🀒", # MAHJONG TILE THREE OF BAMBOOS
        "🀓", # MAHJONG TILE FOUR OF BAMBOOS
        "🀔", # MAHJONG TILE FIVE OF BAMBOOS
        "🀕", # MAHJONG TILE SIX OF BAMBOOS
        "🀖", # MAHJONG TILE SEVEN OF BAMBOOS
        "🀗", # MAHJONG TILE EIGHT OF BAMBOOS
        "🀘", # MAHJONG TILE NINE OF BAMBOOS
        "🀙", # MAHJONG TILE ONE OF CIRCLES
        "🀚", # MAHJONG TILE TWO OF CIRCLES
        "🀛", # MAHJONG TILE THREE OF CIRCLES
        "🀜", # MAHJONG TILE FOUR OF CIRCLES
        "🀝", # MAHJONG TILE FIVE OF CIRCLES
        "🀞", # MAHJONG TILE SIX OF CIRCLES
        "🀟", # MAHJONG TILE SEVEN OF CIRCLES
        "🀠", # MAHJONG TILE EIGHT OF CIRCLES
        "🀡", # MAHJONG TILE NINE OF CIRCLES
    ]

    @staticmethod
    def get_tile(idx):
        return MahjongTile(
            id = idx,
            value = MahjongTiles.numbers[idx],
            suit = MahjongTiles.types[idx],
            tile = MahjongTiles.tiles[idx],
        )

    @staticmethod
    def get_pon(tile):
        return [tile, tile, tile]

    @staticmethod
    def get_straight(tile):
        tiles = MahjongTiles.get_pon(tile)

        while(tile.value >= 7):
            tile = MahjongTiles.get_tile(tile.id - 1)
        
        tiles[0] = MahjongTiles.get_tile(tile.id)
        tiles[1] = MahjongTiles.get_tile(tile.id + 1)
        tiles[2] = MahjongTiles.get_tile(tile.id + 2)
        return tiles


def get_meld(is_pair=False):
    pon_val = random.randint(1,9)
    is_straight =  pon_val != 9

    if(is_straight):
        tile_id = random.randint(7,34)
        tile = MahjongTiles.get_tile(tile_id)
        tiles = MahjongTiles.get_straight(tile)
    else:
        tile_id = random.randint(0,34)
        tile = MahjongTiles.get_tile(tile_id)
        tiles = MahjongTiles.get_pon(tile)

    if(is_pair):
        del tiles[2]

    return tiles

def get_hand():
    hand = []
    hand.extend(get_meld())
    hand.extend(get_meld())
    hand.extend(get_meld())
    hand.extend(get_meld())
    return hand