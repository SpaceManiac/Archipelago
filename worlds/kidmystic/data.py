from typing import NamedTuple


class P(NamedTuple):
    chapter: str
    level: str
    location_name: str
    item_name_unique: str
    item_name_progressive: str = None

    def id(self):
        return int(self.chapter) * 50 + int(self.level)

    def item_name(self):
        return self.item_name_progressive or self.item_name_unique



stuff = [P(*x.split('\t')) for x in """
0	5	The Grasslands	Armageddon 1
1	4	A Hidden Clearing	Armageddon 2
2	7	Off The Deep End	Armageddon 3
3	8	Armageddon Shrine	Armageddon 4
0	11	Magical Wisdom	Energy Barrage
0	2	Mushy Hollow	Dragon's Flame
0	3	Grassy Knoll	Seeker Bolt
0	4	Just a Puddle	Ice Blast
1	2	Creepy Creek	Inferno
1	6	Spider's Lair	Summon Ptero
1	11	Among the Hedges	Stoneskin
1	5	The Abandoned Village	Berserk
1	3	Mush-Aid	Healing
2	11	The Ballroom	Energy Storm	Energy Barrage
2	6	The Gatehouse	Ice Beam	Ice Blast
2	13	The Guest Chambers	Hyper Inferno	Inferno
2	16	The Vault	Insane Rage	Berserk
2	9	The Library	Life	Healing
3	6	Toasty Caverns	Liquify	Dragon's Flame
3	7	The Mines	Seeker Swarm	Seeker Bolt
3	9	The Caves Of Obnoxiousness	Summon Golem	Summon Ptero
3	10	Bats! Bats! Bats!	Steelskin	Stoneskin
0	12	Abandoned Hut	Grabby Fairy
0	15	The Docks	Runny Fairy
0	16	Plants Gone Wild	Casty Fairy
0	17	Trick Shot Challenge	Blocky Fairy
1	13	The Hidden Temple	Vampy Fairy
1	14	Lost In The Woods	Smashy Fairy
1	15	River Rafting	Cheapy Fairy
1	16	Temple of Kings	Toughy Fairy
2	17	Twisty Passages, All Alike	Richey Fairy
2	18	Violent Eyes A-Flying	Smarty Fairy
2	19	Whack-a-Zoid	Healey Fairy
2	20	The Castle Sewers	Savey Farey
3	12	Red River Rafting	Shooty Fairy
3	13	Smashball	Haggly Fairy
3	14	Puzzling Caverns	Scary Fairy
3	15	Gastro-Pods	Mighty Fairy
4	0	Shop 1A	Felt Hat	Hat Upgrade
4	1	Shop 1B	Moon Hat	Hat Upgrade
4	2	Shop 1C	Checkered Hat	Hat Upgrade
4	3	Shop 1D	Steel Hat	Hat Upgrade
4	4	Shop 1E	Pointy Hat
4	5	Shop 2A	Pine Staff	Staff Upgrade
4	6	Shop 2B	Oak Staff	Staff Upgrade
4	7	Shop 2C	Ironwood Staff	Staff Upgrade
4	8	Shop 2D	Mystical Staff	Staff Upgrade
4	9	Shop 2E	Orb Compass
4	10	Shop 3A	Leather Boots	Boots Upgrade
4	11	Shop 3B	Doc Merlins	Boots Upgrade
4	12	Shop 3C	Lucky Boots	Boots Upgrade
4	13	Shop 3D	Air Lancelots	Boots Upgrade
4	14	Shop 3E	Chicken Feathers
4	15	Shop 4A	Heart Pendant
4	16	Shop 4B	Moon Amulet
4	17	Shop 4C	Lantern
4	18	Shop 4D	Bouncy Crystal
4	19	Shop 4E	Shootin' Socks
4	20	Shop 5A	Soul Pendant
4	21	Shop 5B	Sun Amulet
4	22	Shop 5C	Light of Wisdom
4	23	Shop 5D	Magnetic Headband
""".strip().splitlines()]
