from dataclasses import dataclass
from functools import partial
from BaseClasses import Item, ItemClassification, Location, LocationProgressType, Region
from Options import DefaultOnToggle, PerGameCommonOptions, Toggle
from worlds.AutoWorld import World
from .data import BASE_ID, items, regions, entrances, locations


GAME = "Sleepless Hollow"


@dataclass
class SleeplessOptions(PerGameCommonOptions):
    deathlink: Toggle
    enforce_priority_locations: DefaultOnToggle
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
            # TODO: having >0 but <(num progression items) PRIORITY locations isn't allowed
            #loc.progress_type = row.progress_type
            loc.sleepless_priority_spot = row.progress_type == LocationProgressType.PRIORITY
            if row.access_rule:
                loc.access_rule = partial(row.access_rule, self.player)
            loc.parent_region.locations.append(loc)

        self.multiworld.regions.extend(region_list)
        origin_region.connect(region_list[0])

        self.get_region("Horseradish Hill").add_locations({"Headless Horseradish": None}, SleeplessLocation)

    def create_item(self, item: str, item_classification: ItemClassification = None) -> SleeplessItem:
        return SleeplessItem(
            item,
            item_classification or ItemClassification.filler,
            self.item_name_to_id[item],
            self.player,
        )

    def create_items(self):
        for row in items:
            c = row.item_classification
            for _ in range(row.count):
                self.multiworld.itempool.append(self.create_item(row.name, c))
                if row.name == "Hammer Up":
                    # only the first Hammer Up is progression
                    #c = ItemClassification.useful
                    pass

    def set_rules(self):
        if False and self.options.enforce_priority_locations.value:
            for loc_name in self.location_name_to_id.keys():
                loc = self.get_location(loc_name)
                if loc.sleepless_priority_spot:
                    loc.item_rule = self._require_progression_useful

        self.get_location("Headless Horseradish").place_locked_item(SleeplessItem("Victory", ItemClassification.progression, None, self.player))
        self.multiworld.completion_condition[self.player] = lambda state: state.has("Victory", self.player)

    def _require_progression_useful(self, item: Item) -> bool:
        require = ItemClassification.progression | ItemClassification.useful
        return item.classification & require == require

    def fill_slot_data(self):
        return {
            "deathlink": self.options.deathlink.value,
        }
