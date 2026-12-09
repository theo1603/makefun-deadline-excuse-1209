"""A late excuse that sounds like a person, not a template.

The prompt asks for one short line, so every candidate has to do
three jobs at once: admit the miss, give a reason, and land a small
laugh without sounding like it was polished by a committee.

Candidates I tried on paper first:

1. "Sorry, my laptop died and took the file with it."
   Clean, but it is the oldest excuse in the drawer. Nobody believes
   it, and there is nothing specific enough to remember.

2. "The deadline moved in my head, so I moved with it."
   Cute wordplay, yet it dodges the apology. It reads like a slogan
   rather than something a tired person would actually send.

3. "I finished it three times, just never the version you asked for."
   This has a real shape to it. Still, it blames the brief a little,
   and the rhythm sags in the middle where the joke should tighten.

4. "Sorry it's late - I kept opening the file and closing it again."
   Honest and recognisable. Anyone who has procrastinated knows that
   exact ritual. But "opening and closing" is flat; it describes the
   behaviour without exposing the silly feeling underneath it.

5. A version about staring at the document until it blinked first.
   Funny image, wrong register. It turns the sender into a comedian
   performing for the recipient instead of someone owning the delay.

What I want is confession plus specificity. The best excuse here is
not a disaster, it is a small, embarrassing truth: the work was
visited often and advanced rarely. That contrast is where the humour
lives, and it also makes the apology feel sincere rather than slick.

My first draft kept the ritual but stated it plainly, so I revised
it to name the motive: opening the file every day just to feel close
to finishing it. That feeling, not the clicking, is the real story,
and it is what makes the final line land harder than the draft.

Length is comfortably inside the gate either way, so there is room
for one precise phrase instead of piling on extra clauses.
"""

LINE = "Sorry it's late — I opened the file every day this week just to feel close to finishing it."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
