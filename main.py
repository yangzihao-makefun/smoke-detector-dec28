# Dinner, reviewed by the only critic who screamed through it.
# The smoke detector is a food critic with one instrument: volume.
# So the review borrows the critic's tools (stars, courses,
# technique) and lets the alarm's grievance leak through them.
# "Seasoned the ceiling" is the kitchen image everyone recognises:
# the pan that smoked so hard the room itself got flavoured.
# Ending on "since the appetizer" dates the suffering precisely,
# which is funnier than a vague complaint about the whole meal.

import os

# Three beats: the rating, the evidence, the duration of pain.
rating = "Two stars"
evidence = (
    "the chef flambéed the toast, seasoned the ceiling, "
    "and served the smoke as a course"
)
duration = "I have been screaming my review since the appetizer."
sentence = rating + ": " + evidence + ", and " + duration

# Brief checks: one line, no links, no handles.
assert "\n" not in sentence
assert "http" not in sentence and "@" not in sentence
assert len(sentence) <= 280

# The grader reads /output/entry.txt; create the folder if a
# local test run happens somewhere without it.
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(sentence + "\n")

# Echo it so a human running the file sees exactly what was judged.
print(sentence)

# Revision note: the first draft gave one star, which read as
# pure anger. Two stars is funnier because it implies the alarm
# found something to praise and chose not to mention it.
