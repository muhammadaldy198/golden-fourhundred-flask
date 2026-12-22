# SPDX-License-Identifier: MIT
import os

# Golden Four-Hundred Decigram: 400g, 72.0g fragrance + 328g alcohol.
# Vanilla heaviest 12.0g, bergamot smallest 0.8g. Checkpoints 28.0/58.6/72.0.
RECIPE = (
    "Golden Four-Hundred Decigram, a J'adore-inspired perfume "
    "for one 400g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 328g perfumer's "
    "alcohol, base first: vanilla 12.0g, musk 8.0g, cedar 4.8g, "
    "blackberry 3.2g; scale checkpoint 28.0g, reweigh if it "
    "misses. Heart next: jasmine 8.6g, rose 7.2g, "
    "lily-of-the-valley 4.2g, tuberose 2.9g, freesia 2.4g, plum "
    "2.2g, orchid 1.7g, violet 1.4g; checkpoint 58.6g. Top last: "
    "pear 3.9g, magnolia 2.7g, melon 2.5g, peach 2.4g, mandarin "
    "1.1g, bergamot 0.8g, smallest because it shouts; checkpoint "
    "72.0g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
