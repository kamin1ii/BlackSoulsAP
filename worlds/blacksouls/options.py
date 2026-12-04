from dataclasses import dataclass

from Options import Choice, DefaultOnToggle, Range, Toggle, PerGameCommonOptions, StartInventoryPool


class Goal(Choice):
    """Which ending finishes your game.
    Any Ending counts whichever ending you reach first, a companion's ending after Cinderella included.
    Ending A and Ending B are reached by defeating Cinderella in the Lost Empire. Ending A also needs Elma, Victoria,
    Dorothy, Jeanne, Catherine and Miranda in the Holy Forest, a contract with Elisabeth, Goose as your lover, none of
    them dead or turned demonbeast and 0 Sin. The logic does not track any of that.
    Ending C is the fairytale book route through Alice's Library. Picking it always shuffles the fairytale books
    into the item pool and you need Fairytale Books Needed of them on Alice's shelves to pull the lever.
    Ending D is the route through Kun-Yan."""
    display_name = "Goal"
    option_any_ending = 0
    option_ending_a = 1
    option_ending_b = 2
    option_ending_c = 3
    option_ending_d = 4
    default = 0


class RandomizeFairyTaleBooks(Toggle):
    """Shuffle all 32 fairytale books into the item pool, so they can turn up in other worlds and other players can
    send them to you. Bosses stop dropping their books and every book spot becomes a check.
    When off, every book stays where the normal game gives it. Ending C turns this on by itself."""
    display_name = "Randomize Fairytale Books"


class FairyTaleBooksNeeded(Range):
    """How many fairytale books Alice's Library wants before the lever to Ending C works. The normal game wants all 32.
    The inner library room opens once you have shelved this many minus the 8 books that belong in there.
    Only matters when the goal is Ending C."""
    display_name = "Fairytale Books Needed"
    range_start = 1
    range_end = 32
    default = 32


class UniqueChecksOnly(Toggle):
    """Only make a check for each unique item, the way BLACK SOULS II does it. Weapons, rings, spells, key items and
    fairytale books get one check each and every consumable spot gives its normal item.
    This cuts the world from 600+ checks to around 100, plus the boss kills."""
    display_name = "Unique Checks Only"


class SkipKunYan(Toggle):
    """Kun-Yan is the Ending D dungeon, the underground world past the Tainted Bog that leads into the Ending D route.
    With this on it has no checks and its pickups and bosses give their normal items."""
    display_name = "Skip Kun-Yan Checks"


class SkipLostEmpire(Toggle):
    """The Lost Empire has no checks. Its pickups and bosses give their normal items."""
    display_name = "Skip Lost Empire Checks"


class SkipAtlantica(Toggle):
    """Sunken Atlantica, where the Little Mermaid lives, has no checks, Hotel Poseidon and the locked houses included.
    Its pickups and bosses give their normal items."""
    display_name = "Skip Atlantica Checks"


class ShufflePrincesses(Toggle):
    """The four demonic princesses swap rooms. Each one keeps her own fight, covenant and book, so her checks move
    with her and the logic follows."""
    display_name = "Shuffle Demonic Princesses"


class ShuffleCompanions(Toggle):
    """Where you would meet one companion you get another instead. The scene keeps its place and dialogue but shows
    her walking sprite, and she then waits at her usual spot in the Holy Forest. All ten companions are in it, Leaf,
    Dorothy, Elma, Victoria, Goose, Jeanne, Miranda, Red Hood, Catherine and Elisabeth."""
    display_name = "Shuffle Companions"


class BossShuffle(DefaultOnToggle):
    """Shuffle which boss you fight in each boss arena. Fairytale bosses, the ones that drop a fairytale book, trade
    arenas only with each other and bring their book along, the rest trade among themselves. The Tortoise and Hare
    knights count as one boss. Story progress and the boss check stay tied to the arena, not the boss."""
    display_name = "Boss Shuffle"


class ShuffleSpecialBosses(Toggle):
    """Cinderella, Mary Sue, Baphomet (the Black Trial at the bottom of Kun-Yan), the Black Goat (the last fight of the
    Ending D route) and mimics trade arenas with the fairytale bosses. Every fairytale book then drops in the same
    place as in the normal game to prevent Ending C softlocks, so leave this off for a more random game. Needs Boss
    Shuffle."""
    display_name = "Shuffle Final Bosses"


class BossScaling(DefaultOnToggle):
    """Scale a shuffled boss so its HP and damage match the boss that normally lives in that arena."""
    display_name = "Boss Scaling"


class EnemyShuffle(DefaultOnToggle):
    """Shuffle the regular enemy groups you meet on maps."""
    display_name = "Enemy Shuffle"


class EnemyScaling(DefaultOnToggle):
    """Scale a shuffled enemy group so its HP, damage and souls match the group it replaces. Off keeps each group's
    own strength and souls."""
    display_name = "Enemy Scaling"


class PauseMenuChecklist(DefaultOnToggle):
    """Adds a Checklist entry to the in-game pause menu, the one you open with the menu button while walking around.
    It lists every check in your slot by area and ticks off the ones you have done. Off leaves the pause menu as the
    normal game has it."""
    display_name = "Pause Menu Checklist"


class DorothyTargetsInLogic(Toggle):
    """The Scarecrow, Tin Man and Lion from Dorothy's training. Off they only hold filler, since locking her up before
    her training makes them missable. On they are normal checks that the logic only expects after all four princess
    rooms, so you can always loop to new game plus by killing Cinderella and get them there."""
    display_name = "Dorothy's Targets in Logic"


class ShufflePrologue(DefaultOnToggle):
    """Include the prologue's pig fights and the dragon in Boss Shuffle and Enemy Shuffle. Off keeps the opening
    fights as the normal game has them."""
    display_name = "Shuffle the Prologue"


@dataclass
class BlackSoulsOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    goal: Goal
    randomize_fairy_tale_books: RandomizeFairyTaleBooks
    fairy_tale_books_needed: FairyTaleBooksNeeded
    unique_checks_only: UniqueChecksOnly
    skip_kun_yan: SkipKunYan
    skip_lost_empire: SkipLostEmpire
    skip_atlantica: SkipAtlantica
    shuffle_princesses: ShufflePrincesses
    shuffle_companions: ShuffleCompanions
    boss_shuffle: BossShuffle
    shuffle_special_bosses: ShuffleSpecialBosses
    boss_scaling: BossScaling
    enemy_shuffle: EnemyShuffle
    enemy_scaling: EnemyScaling
    shuffle_prologue: ShufflePrologue
    pause_menu_checklist: PauseMenuChecklist
    dorothy_targets_in_logic: DorothyTargetsInLogic
