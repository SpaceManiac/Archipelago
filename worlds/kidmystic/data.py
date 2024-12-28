import functools
from typing import Callable, NamedTuple
from BaseClasses import CollectionState, ItemClassification


BASE_ID = 1234  # TODO


class P(NamedTuple):
    chapter: int
    level: int
    location_access_rule: Callable[[int, CollectionState], bool]
    location_name: str
    item_name: str
    item_classification: ItemClassification

    def id(self):
        return int(self.chapter) * 50 + int(self.level)


def has(item: str, count: int, player: int, state: CollectionState) -> bool:
    return state.has(item, player, count)


never = lambda player, state: False
always = lambda player, state: True
ch1 = functools.partial(has, "Chapter 1: Over the River", 1)
ch2 = functools.partial(has, "Chapter 2: Through the Woods", 1)
ch3 = functools.partial(has, "Chapter 3: Spooky Castle", 1)
ch4 = functools.partial(has, "Chapter 4: Beneath the Castle", 1)
ch1p = lambda p: functools.partial(has, "Chapter 1 Progress", p)
ch2p = lambda p: functools.partial(has, "Chapter 2 Progress", p)
ch3p = lambda p: functools.partial(has, "Chapter 3 Progress", p)
ch4p = lambda p: functools.partial(has, "Chapter 4 Progress", p)


def ch3l_(l: int, player: int, state: CollectionState) -> bool:
    return any(
        loc.player == player and loc.address == BASE_ID + 2 * 50 + 20 + l
        for loc in state.locations_checked
    )


ch3l = lambda l: functools.partial(ch3l_, l)


challenge = never
money = lambda amt: always
xp = lambda amt: always


stuff = [
P(0, 5, ch1, 'The Grasslands', 'Armageddon Grip', ItemClassification.useful),
P(1, 4, ch2, 'A Hidden Clearing', 'Armageddon Guard L', ItemClassification.useful),
P(2, 7, ch3, 'Off The Deep End', 'Armageddon Guard R', ItemClassification.useful),
P(3, 8, ch4, 'Armageddon Shrine', 'Armageddon Blade', ItemClassification.useful),
P(0, 11, ch1, 'Magical Wisdom', 'Energy Barrage', ItemClassification.useful),
P(0, 2, ch1, 'Mushy Hollow', "Dragon's Flame", ItemClassification.useful),
P(0, 3, ch1, 'Grassy Knoll', 'Seeker Bolt', ItemClassification.useful),
P(0, 4, ch1, 'Just a Puddle', 'Ice Blast', ItemClassification.useful),
P(1, 2, ch2, 'Creepy Creek', 'Inferno', ItemClassification.useful),
P(1, 6, ch2, "Spiders' Lair", 'Summon Ptero', ItemClassification.useful),
P(1, 11, ch2, 'Among the Hedges', 'Stoneskin', ItemClassification.useful),
P(1, 5, ch2, 'The Abandoned Village', 'Berserk', ItemClassification.useful),
P(1, 3, ch2, 'Mush-Aid', 'Healing', ItemClassification.useful),
P(2, 11, ch3l(10), 'The Ballroom', 'Energy Barrage', ItemClassification.useful),
P(2, 6, ch3, 'The Gatehouse', 'Ice Blast', ItemClassification.useful),
P(2, 13, ch3l(12), 'The Guest Chambers', 'Inferno', ItemClassification.useful),
P(2, 16, ch3l(14), 'The Vault', 'Berserk', ItemClassification.useful),
P(2, 9, ch3l(8), 'The Library', 'Healing', ItemClassification.useful),
P(3, 6, ch4, 'Toasty Caverns', "Dragon's Flame", ItemClassification.useful),
P(3, 7, ch4, 'The Mines', 'Seeker Bolt', ItemClassification.useful),
P(3, 9, ch4, 'The Caves Of Obnoxiousness', 'Summon Ptero', ItemClassification.useful),
P(3, 10, ch4, 'Bats! Bats! Bats!', 'Stoneskin', ItemClassification.useful),
P(0, 12, ch1, 'Abandoned Hut', 'Grabby Fairy', ItemClassification.useful),
P(0, 15, ch1, 'The Docks', 'Runny Fairy', ItemClassification.useful),
P(0, 16, ch1, 'Plants Gone Wild', 'Casty Fairy', ItemClassification.useful),
P(0, 17, ch1, 'Trick Shot Challenge', 'Blocky Fairy', ItemClassification.useful),
P(1, 13, ch2, 'The Hidden Temple', 'Vampy Fairy', ItemClassification.useful),
P(1, 14, ch2, 'Lost In The Woods', 'Smashy Fairy', ItemClassification.useful),
P(1, 15, ch2, 'River Rafting', 'Cheapy Fairy', ItemClassification.useful),
P(1, 16, ch2, 'Temple Of Kings', 'Toughy Fairy', ItemClassification.useful),
P(2, 17, ch3p(1), 'Twisty Passages, All Alike', 'Richey Fairy', ItemClassification.useful),
P(2, 18, ch3p(1), 'Violent Eyes A-Flying', 'Smarty Fairy', ItemClassification.useful),
P(2, 19, ch3p(1), 'Whack-a-Zoid', 'Healey Fairy', ItemClassification.useful),
P(2, 20, ch3, 'The Castle Sewers', 'Savey Fairy', ItemClassification.useful),
P(3, 12, ch4, 'Red River Rafting', 'Shooty Fairy', ItemClassification.useful),
P(3, 13, ch4, 'Smashball', 'Haggly Fairy', ItemClassification.useful),
P(3, 14, ch4, 'Puzzling Caverns', 'Scary Fairy', ItemClassification.useful),
P(3, 15, ch4, 'Gastro-Pods', 'Mighty Fairy', ItemClassification.useful),
P(4, 0, money(30), 'Shop 1A', 'Hat Upgrade', ItemClassification.useful),
P(4, 1, money(120), 'Shop 1B', 'Hat Upgrade', ItemClassification.useful),
P(4, 2, money(400), 'Shop 1C', 'Hat Upgrade', ItemClassification.useful),
P(4, 3, money(2000), 'Shop 1D', 'Hat Upgrade', ItemClassification.useful),
P(4, 4, money(1000), 'Shop 1E', 'Pointy Hat', ItemClassification.useful),
P(4, 5, money(70), 'Shop 2A', 'Staff Upgrade', ItemClassification.useful),
P(4, 6, money(180), 'Shop 2B', 'Staff Upgrade', ItemClassification.useful),
P(4, 7, money(600), 'Shop 2C', 'Staff Upgrade', ItemClassification.useful),
P(4, 8, money(3500), 'Shop 2D', 'Staff Upgrade', ItemClassification.useful),
P(4, 9, money(400), 'Shop 2E', 'Orb Compass', ItemClassification.useful),
P(4, 10, money(20), 'Shop 3A', 'Boots Upgrade', ItemClassification.useful),
P(4, 11, money(100), 'Shop 3B', 'Boots Upgrade', ItemClassification.useful),
P(4, 12, money(250), 'Shop 3C', 'Boots Upgrade', ItemClassification.useful),
P(4, 13, money(2000), 'Shop 3D', 'Boots Upgrade', ItemClassification.useful),
P(4, 14, money(350), 'Shop 3E', 'Chicken Feathers', ItemClassification.useful),
P(4, 15, money(800), 'Shop 4A', 'Heart Pendant', ItemClassification.useful),
P(4, 16, money(1200), 'Shop 4B', 'Moon Amulet', ItemClassification.useful),
P(4, 17, money(220), 'Shop 4C', 'Lantern', ItemClassification.useful),
P(4, 18, money(2200), 'Shop 4D', 'Bouncy Crystal', ItemClassification.useful),
P(4, 19, money(700), 'Shop 4E', "Shootin' Socks", ItemClassification.useful),
P(4, 20, money(900), 'Shop 5A', 'Soul Pendant', ItemClassification.useful),
P(4, 21, money(750), 'Shop 5B', 'Sun Amulet', ItemClassification.useful),
P(4, 22, money(1500), 'Shop 5C', 'Light of Wisdom', ItemClassification.useful),
P(4, 23, money(450), 'Shop 5D', 'Magnetic Headband', ItemClassification.useful),
P(5, 0, always, '0 xp', 'Chapter 1: Over the River', ItemClassification.progression),
P(5, 1, xp(20), '20 xp', 'Level Up', ItemClassification.useful),
P(5, 2, xp(80), '60 xp', 'Level Up', ItemClassification.useful),
P(5, 3, xp(200), '120 xp', 'Level Up', ItemClassification.useful),
P(5, 4, xp(400), '200 xp', 'Level Up', ItemClassification.useful),
P(5, 5, xp(700), '300 xp', 'Level Up', ItemClassification.useful),
P(5, 6, xp(1120), '420 xp', 'Level Up', ItemClassification.useful),
P(5, 7, xp(1680), '560 xp', 'Level Up', ItemClassification.useful),
P(5, 8, xp(2400), '720 xp', 'Level Up', ItemClassification.useful),
P(5, 9, xp(3300), '900 xp', 'Level Up', ItemClassification.useful),
P(5, 10, xp(4400), '1100 xp', 'Level Up', ItemClassification.useful),
P(5, 11, xp(5720), '1320 xp', 'Level Up', ItemClassification.useful),
P(5, 12, xp(7280), '1560 xp', 'Level Up', ItemClassification.useful),
P(5, 13, xp(9100), '1820 xp', 'Level Up', ItemClassification.useful),
P(5, 14, xp(11200), '2100 xp', 'Level Up', ItemClassification.useful),
P(5, 15, xp(13600), '2400 xp', 'Level Up', ItemClassification.useful),
P(5, 16, xp(16320), '2720 xp', 'Level Up', ItemClassification.useful),
P(5, 17, xp(19380), '3060 xp', 'Level Up', ItemClassification.useful),
P(5, 18, xp(22800), '3420 xp', 'Level Up', ItemClassification.useful),
P(5, 19, xp(26600), '3800 xp', 'Level Up', ItemClassification.useful),
P(5, 20, xp(30800), '4200 xp', 'Level Up', ItemClassification.useful),
P(5, 21, xp(35420), '4620 xp', 'Level Up', ItemClassification.useful),
P(5, 22, xp(40480), '5060 xp', 'Level Up', ItemClassification.useful),
P(5, 23, xp(46000), '5520 xp', 'Level Up', ItemClassification.useful),
P(5, 24, xp(52000), '6000 xp', 'Level Up', ItemClassification.useful),
P(5, 25, xp(58500), '6500 xp', 'Level Up', ItemClassification.useful),
P(5, 26, xp(65520), '7020 xp', 'Level Up', ItemClassification.useful),
P(5, 27, xp(73080), '7560 xp', 'Level Up', ItemClassification.useful),
P(5, 28, xp(81200), '8120 xp', 'Level Up', ItemClassification.useful),
P(5, 29, xp(89900), '8700 xp', 'Level Up', ItemClassification.useful),
P(5, 30, xp(99200), '9300 xp', 'Level Up', ItemClassification.useful),
P(5, 31, xp(109120), '9920 xp', 'Level Up', ItemClassification.useful),
P(5, 32, xp(119680), '10560 xp', 'Level Up', ItemClassification.useful),
P(5, 33, xp(130900), '11220 xp', 'Level Up', ItemClassification.useful),
P(5, 34, xp(142800), '11900 xp', 'Level Up', ItemClassification.useful),
P(5, 35, xp(155400), '12600 xp', 'Level Up', ItemClassification.useful),
P(5, 36, xp(168720), '13320 xp', 'Level Up', ItemClassification.useful),
P(5, 37, xp(182780), '14060 xp', 'Level Up', ItemClassification.useful),
P(5, 38, xp(197600), '14820 xp', 'Level Up', ItemClassification.useful),
P(5, 39, xp(213200), '15600 xp', 'Level Up', ItemClassification.useful),
P(5, 40, xp(229600), '16400 xp', 'Level Up', ItemClassification.useful),
P(5, 41, xp(246820), '17220 xp', 'Level Up', ItemClassification.useful),
P(5, 42, xp(264880), '18060 xp', 'Level Up', ItemClassification.useful),
P(5, 43, xp(283800), '18920 xp', 'Level Up', ItemClassification.useful),
P(5, 44, xp(303600), '19800 xp', 'Level Up', ItemClassification.useful),
P(5, 45, xp(324300), '20700 xp', 'Level Up', ItemClassification.useful),
P(5, 46, xp(345920), '21620 xp', 'Level Up', ItemClassification.useful),
P(5, 47, xp(368480), '22560 xp', 'Level Up', ItemClassification.useful),
P(5, 48, xp(392000), '23520 xp', 'Level Up', ItemClassification.useful),
P(5, 49, xp(416500), '24500 xp', 'Level Up', ItemClassification.useful),
P(0, 22, ch1, 'Pass: Mushy Hollow', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 23, ch1, 'Pass: Grassy Knoll', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 24, ch1, 'Pass: Just a Puddle', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 25, ch1, 'Pass: The Grasslands', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 30, ch1, 'Pass: Fireballs', 'Nothing', ItemClassification.filler),
P(0, 31, ch1, 'Pass: Magical Wisdom', 'Nothing', ItemClassification.filler),
P(0, 32, ch1, 'Pass: Abandoned Hut', 'Nothing', ItemClassification.filler),
P(0, 33, ch1, "Pass: Doors n' More", 'Nothing', ItemClassification.filler),
P(0, 34, ch1p(7), 'Pass: The Bridge', 'Chapter 2: Through the Woods', ItemClassification.progression),
P(0, 35, ch1, 'Pass: The Docks', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 36, ch1, 'Pass: Plants Gone Wild', 'Chapter 1 Progress', ItemClassification.progression),
P(0, 37, ch1, 'Pass: Trick Shot Challenge', 'Chapter 1 Progress', ItemClassification.progression),
P(1, 22, ch2, 'Pass: Creepy Creek', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 23, ch2, 'Pass: Mush-Aid', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 24, ch2, 'Pass: A Hidden Clearing', 'Nothing', ItemClassification.filler),
P(1, 25, ch2, 'Pass: The Abandoned Village', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 26, ch2, "Pass: Spiders' Lair", 'Chapter 2 Progress', ItemClassification.progression),
P(1, 31, ch2, 'Pass: Among the Hedges', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 32, ch2p(9), 'Pass: Spooky Pass', 'Chapter 3: Spooky Castle', ItemClassification.progression),
P(1, 33, ch2, 'Pass: The Hidden Temple', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 34, ch2, 'Pass: Lost In The Woods', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 35, ch2, 'Pass: River Rafting', 'Chapter 2 Progress', ItemClassification.progression),
P(1, 36, ch2, 'Pass: Temple Of Kings', 'Chapter 2 Progress', ItemClassification.progression),
P(2, 26, ch3, 'Pass: The Gatehouse', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 27, ch3, 'Pass: Off The Deep End', 'Nothing', ItemClassification.filler),
P(2, 28, ch3p(1), 'Pass: Guardian Of The Tower 1', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 29, ch3l(8), 'Pass: The Library', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 30, ch3p(1), 'Pass: Guardian Of The Tower 2', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 31, ch3l(10), 'Pass: The Ballroom', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 32, ch3p(1), 'Pass: Guardian Of The Tower 3', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 33, ch3l(12), 'Pass: The Guest Chambers', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 34, ch3p(1), 'Pass: Guardian Of The Tower 4', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 35, ch3p(13), 'Pass: The Keep', 'Chapter 4: Beneath the Castle', ItemClassification.progression),
P(2, 36, ch3l(14), 'Pass: The Vault', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 37, ch3p(1), 'Pass: Twisty Passages, All Alike', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 38, ch3p(1), 'Pass: Violent Eyes A-Flying', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 39, ch3p(1), 'Pass: Whack-A-Zoid!', 'Chapter 3 Progress', ItemClassification.progression),
P(2, 40, ch3, 'Pass: The Castle Sewers', 'Chapter 3 Progress', ItemClassification.progression),
P(3, 26, ch4, 'Pass: Toasty Caverns', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 27, ch4, 'Pass: The Mines', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 28, ch4, 'Pass: Armageddon Shrine', 'Nothing', ItemClassification.filler),
P(3, 29, ch4, 'Pass: Caves of Obnoxiousness', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 30, ch4, 'Pass: Bats! Bats! Bats!', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 31, ch4p(8), 'Defeat Bobby Khan', 'Victory', ItemClassification.progression),
P(3, 32, ch4, 'Pass: Red River Rafting', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 33, ch4, 'Pass: Smashball', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 34, ch4, 'Pass: Puzzling Caverns', 'Chapter 4 Progress', ItemClassification.progression),
P(3, 35, ch4, 'Pass: Gastro-Pods', 'Chapter 4 Progress', ItemClassification.progression),
]
