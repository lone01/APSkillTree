from typing import Dict
from BaseClasses import CollectionState, MultiWorld
from worlds.AutoWorld import World
from .Regions import connect_regions
from .Locations import location_table
from .Options import APSkillTreeOptions
import re



def set_rules(world: World, extra_walls_table: Dict[str, str]):

    player = world.player
    multiworld = world.multiworld

    connect_regions(world, "Menu", "Tree 1", None)
    

    multiworld.completion_condition[player] = lambda state: goal_rule(state, world)




def goal_rule(state: CollectionState, world: World) -> bool:

    player = world.player
    multiworld = world.multiworld

    can_goal = True
    
    return can_goal