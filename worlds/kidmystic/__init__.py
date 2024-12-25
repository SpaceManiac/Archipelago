from BaseClasses import Item, ItemClassification, Location, Region
from worlds.AutoWorld import World
from .data import stuff


class KmItem(Item):
    game = "Kid Mystic"


class KmLocation(Location):
    game = "Kid Mystic"


BASE_ID = 1234


class KidMysticWorld(World):
    game = "Kid Mystic"

    base_id = BASE_ID  # TODO

    item_name_to_id = {row.item_name(): BASE_ID + row.id() for row in stuff}
    location_name_to_id = {row.location_name: BASE_ID + row.id() for row in stuff}

    def create_regions(self):
        origin_region = Region(self.origin_region_name, self.player, self.multiworld)
        self.multiworld.regions.append(origin_region)

        for chapter in range(5):
            region = Region(
                ["Chapter 1", "Chapter 2", "Chapter 3", "Chapter 4", "Shop"][chapter],
                self.player,
                self.multiworld,
            )
            region.locations.extend(
                KmLocation(self.player, row.location_name, BASE_ID + row.id(), region)
                for row in stuff
                if int(row.chapter) == chapter
            )
            self.multiworld.regions.append(region)
            origin_region.connect(region)

    def create_item(self, item: str) -> KmItem:
        return KmItem(
            item, ItemClassification.progression, self.item_name_to_id[item], self.player
        )

    def create_items(self):
        for row in stuff:
            self.multiworld.itempool.append(self.create_item(row.item_name()))
