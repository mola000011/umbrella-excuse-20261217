"""Umbrella Excuse - iShowSpeed one-line excuse.

Angle: the umbrella is an employee who quietly resigned after years
of unpaid overtime, and HR still hasn't noticed he's gone.
"""
import sys

# The hyphen is a plain ASCII "-" on purpose: the entry text is
# byte-exact, so no fancy punctuation may sneak in.

TEXT = "I didn't vanish in the rain - I resigned quietly after years of unpaid overtime, and HR still hasn't noticed I'm gone."

sys.stdout.write(TEXT)
