from dataclasses import dataclass
from functools import partial
from BaseClasses import Item, ItemClassification, Location, Region
from Options import PerGameCommonOptions, Toggle
from worlds.AutoWorld import World
from .data import BASE_ID, items, regions, entrances, locations


GAME = "Sleepless Hollow"


@dataclass
class SleeplessOptions(PerGameCommonOptions):
    deathlink: Toggle
    entrance_randomizer: Toggle


class SleeplessItem(Item):
    game = GAME


class SleeplessLocation(Location):
    game = GAME


class SleeplessHollowWorld(World):
    game = GAME
    base_id = BASE_ID

    options_dataclass = SleeplessOptions
    options: SleeplessOptions

    item_name_to_id = {row.name: BASE_ID + row.id for row in items}
    location_name_to_id = {row.name: BASE_ID + row.id for row in locations}

    def create_regions(self):
        origin_region = Region(self.origin_region_name, self.player, self.multiworld)
        self.multiworld.regions.append(origin_region)

        region_list = [
            Region(row.name, self.player, self.multiworld) for row in regions
        ]

        for row in entrances:
            src = region_list[row.src]
            src.connect(
                region_list[row.dest],
                f"{src.name} {row.name}" if row.name else None,
                partial(row.access_rule, self.player) if row.access_rule else None,
            )

        for row in locations:
            loc = SleeplessLocation(
                self.player, row.name, BASE_ID + row.id, region_list[row.parent_region]
            )
            if row.access_rule:
                loc.access_rule = partial(row.access_rule, self.player)
            loc.parent_region.locations.append(loc)

        self.multiworld.regions.extend(region_list)
        origin_region.connect(region_list[0])

    def create_item(self, item: str, row=None) -> SleeplessItem:
        return SleeplessItem(
            item,
            row.item_classification if row else ItemClassification.filler,
            self.item_name_to_id[item],
            self.player,
        )

    def create_items(self):
        for row in items:
            for _ in range(row.count):
                self.multiworld.itempool.append(self.create_item(row.name, row))

        # TODO: create Victory event

    def fill_slot_data(self):
        return {
            "deathlink": self.options.deathlink.value,
        }
