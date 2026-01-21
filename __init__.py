from typing import Any, Dict, List

from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld, World
from worlds.LauncherComponents import Component, components, launch_subprocess, Type
from .Items import APSTItem, APSTItemData, get_items_by_category, item_table
from .Locations import APSTLocation, location_table
from .Options import apst_option_groups, APSkillTreeOptions
from .Regions import create_regions
from .Rules import set_rules, goal_rule
import random


class APSkillTreeWebWorld(WebWorld):
    theme = "ice"
    
    '''
    setup_en = Tutorial(
        tutorial_name="Start Guide",
        description="A guide to setting up AP Skill Tree.",
        language="English",
        file_name="guide_en.md",
        link="guide/en",
        authors=["lone"]
    )

    tutorials = [setup_en]
    '''

    option_groups = apst_option_groups

class APSkillTreeWorld(World):
    """
    AP Skill Tree
    """
    game = "AP Skill Tree"
    web = APSkillTreeWebWorld()
    #option_definitions = apst_options
    options_dataclass = APSkillTreeOptions
    options: APSkillTreeOptions

    item_name_to_id = {name: data.address for name, data in item_table.items()}
    location_name_to_id = {name: data.address for name, data in location_table.items()}

    #ut_can_gen_without_yaml = True

    def generate_early(self):

        tree_type = self.options.tree_formation.value
    
    self.extra_walls_table = create_extra_walls(self)
    #def get_setting(self, name: str):
    #    return getattr(self.multiworld, name)[self.player]

    def fill_slot_data(self) -> dict:
        slot_data_dict = {option_name: self.get_setting(option_name).value for option_name in apskilltree_options}
        

    def create_items(self):
        item_pool: List[APSTItem] = []
        character_list = []
        total_locations = len(self.multiworld.get_unfilled_locations(self.player))
        number_placed_item = 0
        
        for name, data in item_table.items():
            quantity = data.max_quantity

            # Categories to be ignored, they will be added in a later stage.
            if data.category == "Junk":
                continue

            # Add items in universal categories to the pool
            if (data.category == "Points"):
                item_pool += [self.create_item(name) for _ in range(0, quantity)]

        # Fill any empty locations with filler items.
        self.junk_pool = self.create_junk_pool()

        filler = self.random.choices(*zip(*self.junk_pool.items()), k=total_locations - len(item_pool))
        item_pool += [self.create_item(name) for name in filler]

        self.multiworld.itempool += item_pool

    def get_filler_item_name(self) -> str:
        return self.multiworld.random.choices([filler for filler in self.junk_pool.keys()], list(self.junk_pool.values), k=1)[0]

    def create_item(self, name: str) -> APSTItem:
        data = item_table[name]
        return APSTItem(name, data.classification, data.address, self.player)

    def create_junk_pool(self) -> Dict[str, int]:
        junk_pool: Dict[str, int] = {}
        junk_pool = {
            "Filler": 1
        }
        return junk_pool

    def set_rules(self):
        set_rules(self)

    def create_regions(self):
        create_regions(self)

    @staticmethod
    def interpret_slot_data(slot_data: Dict[str, Any]) -> Dict[str, Any]:
        return slot_data