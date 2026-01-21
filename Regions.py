from typing import Dict, List, NamedTuple, Optional

from BaseClasses import MultiWorld, Region, Entrance
from worlds.AutoWorld import World
from .Locations import APSTLocation, location_table, cat_location_table, strange_cat_location_table, costume_location_table, hidden_costume_location_table, get_locations_by_category
from .Options import APSkillTreeOptions

class APSTRegionData(NamedTuple):
	locations: Optional[List[str]]
	region_exits: Optional[List[str]]

def create_regions(world: World):

	player = world.player
	multiworld = world.multiworld
	
	regMenu = Region("Menu", player, multiworld)
	multiworld.regions.append(regMenu)

	regTree1 = Region("Tree 1", player, multiworld)
	tree1LocNames = list(filter(lambda x: "Tree 1 - " in x, location_table))
	regTree1.locations += [APSTLocation(player, loc_name, location_table[loc_name].address, regTree1) for loc_name in tree1LocNames]
	multiworld.regions.append(regTree1)


def create_region(world: World, name: str, data: APSTRegionData):

	player = world.player
	multiworld = world.multiworld

	region = Region(name, player, multiworld)
	if data.locations:
		for loc_name in data.locations:
			loc_data = location_table.get(loc_name)
			location = APSTLocation(player, loc_name, loc_data.code if loc_data else None, region)
			region.locations.append(location)

	return region

def connect_regions(world: World, source: str, target: str, rule=None, twoway=False):

	player = world.player
	multiworld = world.multiworld

	sourceRegion = multiworld.get_region(source, player)
	targetRegion = multiworld.get_region(target, player)
	sourceRegion.connect(targetRegion, rule=rule)
	if twoway:
		targetRegion.connect(sourceRegion, rule=rule)
