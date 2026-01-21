from typing import Dict, NamedTuple, Optional

from BaseClasses import Location

class APSTLocation(Location):
	game: str = "AP Skill Tree"

class APSTLocationData(NamedTuple):
	category: str
	address: Optional[int] = None

def get_locations_by_category(category: str) -> Dict[str, APSTLocationData]:
	location_dict: Dict[str, APSTLocationData] = {}
	for name, data in location_table.items():
		if data.category == category:
			location_dict.setdefault(name, data)

	return location_dict

location_table: Dict[str, APSTLocationData] = {
	"Node 1":		APSTLocationData("Node",   3001),
	
}


# event_location_table: Dict[str, APSTLocationData] = {}