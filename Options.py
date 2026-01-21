from dataclasses import dataclass

from Options import Choice, Range, PerGameCommonOptions

# Numbers are being very heavily fudged throughout this. Open to changing anything. 

MAX_NODE_COUNT = 1000
MAX_TREE_DEPTH = 10
MAX_TREE_LEAVES = 4
MAX_TREE_WIDTH = 200
MAX_FORESIGHT = 10
MAX_NODE_PRICE = 100
MAX_POINT_BUNDLES = 2000
MAX_POINTS_PER_BUNDLE = 100


#TODO include links to reference images for graphs
class TreeFormation(Choice):
    """
    What shape the upgrade tree takes as you progress from the starting node.
    """
    display_name = "Tree Formation"
    option_pyramid = 0
    option_reverse_pyramid = 1
    option_rectangular = 2
    option_diamond = 3
    option_rectangular = 4
    option_irregular1 = 5
    option_irregular2 = 6
    option_irregular3 = 7

class NodeCount(Range):
    """
    The total number of nodes that the graph will contain. This number will be strictly adhered to, which
    means that the following options will be bent in order to make sure that the node count is followed. 
    """
    display_name = "Node Count"
    range_start = 10
    range_end = MAX_NODE_COUNT
    default = 100

class TreeDepth(Range):
    """
    The depth that the tree will take. Keep in mind that this will be impacted by tree formation, 
    and certain trees grow faster than others.
    """
    display_name = "Tree Depth"
    range_start = 1
    range_end = MAX_TREE_DEPTH
    default = 5


# Use one of the two following options. IDK what would be clearer for users/what is feasible to implement.
class TreeLeaves(Range):
    """
    How many leaves each node will have in the tree. Keep in mind that this causes exponential growth.
    """
    display_name = "Tree Leaves"
    range_start = 1
    range_end = MAX_TREE_LEAVES
    default = 2

class TreeWidth(Range):
    """
    How wide the tree should be at the bottom. Some tree formations will override this setting. 
    """
    display_name = "Tree Width"
    range_start = 20
    range_end = MAX_TREE_WIDTH
    default = 50


class Foresight(Range):
    """
    How many layers deep in the tree you are able to see. At level 0, you are not able to 
    preview nodes before purchasing them.
    """
    display_name = "Foresight"
    range_start = 0
    range_end = MAX_FORESIGHT
    default = 1


class NodePrice(Range):
    """
    The price (in upgrade points) to unlock each node.
    """
    display_name = "Node Price"
    range_start = 1
    range_end = MAX_NODE_PRICE
    default = 5

class NumberOfPointBundles(Range):
    """
    The (maximum) number of upgrade point bundles; items that give you 1 or more upgrade points.
    """
    display_name = "Number of Upgrade Point Bundles"
    range_start = 25
    range_end = MAX_POINT_BUNDLES
    default = 250

class MinimumUpgradePointsPerBundle(Range):
    """
    This is another way to choose the number of upgrade point bundles.
    With this option you can choose the minimum number of upgrade points per bundle.
    For example if you make this 2, you will get at least 2 upgrade points at a time.
    """
    display_name = "Minimum Upgrade Points Per Bundle"
    range_start = 1
    range_end = MAX_POINTS_PER_BUNDLE
    default = 1

@dataclass
class APSkillTreeOptions(PerGameCommonOptions):
    tree_formation: TreeFormation
    node_count: NodeCount
    tree_depth: TreeDepth
    tree_leaves: TreeLeaves
    tree_width: TreeWidth
    foresight: Foresight
    node_price: NodePrice
    number_of_point_bundles: NumberOfPointBundles
    minimum_upgrade_points_per_bundle: MinimumUpgradePointsPerBundle

