from dataclasses import dataclass
import functools
from BaseClasses import Item, ItemClassification, Location, Region
from Options import DefaultOnToggle, PerGameCommonOptions, Toggle
from worlds.AutoWorld import World
from .data import BASE_ID, stuff

assert len({row.id() for row in stuff}) == len(stuff)
assert len({row.location_name for row in stuff}) == len(stuff)
assert all(row.item_name for row in stuff)


GAME = "Kid Mystic"
REGION_NAMES = [
    "Chapter 1",
    "Chapter 2",
    "Chapter 3",
    "Chapter 4",
    "Shop",
    "Experience",
]


@dataclass
class KmOptions(PerGameCommonOptions):
    deathlink: Toggle
    randomize_level_ups: DefaultOnToggle


class KmItem(Item):
    game = GAME


class KmLocation(Location):
    game = GAME

    def __init__(self, player, parent, row):
        super().__init__(player, row.location_name, BASE_ID + row.id(), parent)
        self.access_rule = functools.partial(row.location_access_rule, player)


class KidMysticWorld(World):
    game = GAME
    base_id = BASE_ID

    options_dataclass = KmOptions
    options: KmOptions

    item_name_to_id = {row.item_name: BASE_ID + row.id() for row in stuff}
    location_name_to_id = {row.location_name: BASE_ID + row.id() for row in stuff}

    def create_regions(self):
        origin_region = Region(self.origin_region_name, self.player, self.multiworld)
        self.multiworld.regions.append(origin_region)

        for chapter in range(6):
            region = Region(
                REGION_NAMES[chapter],
                self.player,
                self.multiworld,
            )
            region.locations.extend(
                KmLocation(self.player, region, row)
                for row in stuff
                if row.chapter == chapter and row.location_name != "0 xp"
            )
            self.multiworld.regions.append(region)
            origin_region.connect(region)

    def create_item(self, item: str, row=None) -> KmItem:
        return KmItem(
            item,
            row.item_classification if row else ItemClassification.filler,
            self.item_name_to_id[item],
            self.player,
        )

    def create_items(self):
        unplaced_items = {
            row.id(): self.create_item(row.item_name, row) for row in stuff
        }

        def lock_default_item(id):
            loc = self.get_location(self.location_id_to_name[BASE_ID + id])
            item = unplaced_items.pop(id)
            # loc.address = None
            # item.code = None
            loc.place_locked_item(item)

        final_loc = self.get_location("Defeat Bobby Khan")
        victory_item = unplaced_items.pop(final_loc.address - BASE_ID)
        final_loc.place_locked_item(victory_item)
        final_loc.address = None
        self.multiworld.completion_condition[self.player] = lambda state: state.has(
            victory_item.name, self.player
        )

        chapter_ids = [5 * 50 + 0, 0 * 50 + 20 + 14, 1 * 50 + 20 + 12, 2 * 50 + 20 + 15]

        # fixed chapter order
        self.multiworld.push_precollected(unplaced_items.pop(5 * 50 + 0))
        lock_default_item(0 * 50 + 20 + 14)
        lock_default_item(1 * 50 + 20 + 12)
        lock_default_item(2 * 50 + 20 + 15)

        if not self.options.randomize_level_ups:
            # xp gives you levels
            for i in range(1, 50):
                lock_default_item(5 * 50 + i)

        # passing a level just gives you the credit for passing that level
        for chapter in range(4):
            for map in range(24):
                lvl_id = chapter * 50 + 20 + map
                if lvl_id in unplaced_items and lvl_id not in chapter_ids:
                    lock_default_item(chapter * 50 + 20 + map)

        self.multiworld.itempool.extend(unplaced_items.values())

    def fill_slot_data(self):
        return {
            "deathlink": self.options.deathlink.value
        }
