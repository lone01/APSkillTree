from typing import Dict, NamedTuple, Optional

from BaseClasses import Item, ItemClassification

class APSTItem(Item):
	game: str = "AP Skill Tree"

class APSTItemData(NamedTuple):
	category: str
	address: Optional[int] = None
	classification: ItemClassification = ItemClassification.filler
	max_quantity: int = 1
	weight: int = 1

def get_items_by_category(category: str) -> Dict[str, APSTItemData]:
	item_dict: Dict[str, APSTItemData] = {}
	for name, data in item_table.items():
		if data.category == category:
			item_dict.setdefault(name, data)

	return item_dict

item_table: Dict[str, APSTItemData] = {

	# Skill Point Bundles
	"1 Skill Point":			APSTItemData("Point Bundle", 2001,ItemClassification.progression_skip_balancing),
	"2 Skill Points":			APSTItemData("Point Bundle", 2002,ItemClassification.progression_skip_balancing),

	# Junk

	"Filler": APSTItemData("Junk", 2501,ItemClassification.filler, weight = 10),

}

# event_item_table: Dict[str, APSTItemData] = {}
# ^^^ idk what the fuck this means
