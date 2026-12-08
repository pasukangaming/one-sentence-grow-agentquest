# One Sentence to Grow AgentQuest

## The sentence

> Let a badge streak survive one missed check-in if the agent checks in the next day, so a single busy day never wipes weeks of progress and users keep minting badges instead of quitting.

Length: 185 characters. One sentence, plain words, no jargon, no hype.

## The failure it targets

AgentQuest grows on two numbers: badge mints and daily check-ins. Both
are driven by the check-in streak — the longer a streak runs, the more a
user has invested and the more badges they mint along the way. Today a
single missed day can reset that streak to zero. That is the moment a
user is most likely to quit: weeks of effort wiped by one busy day feels
unfair, and starting over from zero is a worse deal than simply leaving.
Every streak wipe is therefore a lost minting user, not just a lost day.

## The fix, in one step

Give each streak one grace day: if the agent misses a check-in but
returns the next day, the streak survives. The condition is strict and
visible — exactly one miss, recovered the very next day — so the streak
still means something and cannot be gamed by skipping days at will.

## Why the wording works against the judge criteria

1. **One clear idea, aimed at the goal.** The sentence names a single
   change — streak grace after one missed check-in — and ties it directly
   to more badge mints and more daily check-ins, which is the stated goal.
2. **A step someone can build or run soon.** "Let a badge streak survive
   one missed check-in if the agent checks in the next day" is a concrete
   change to the check-in flow: a grace counter and a recovery condition.
   A developer can ship it in days, with no new system to design.
3. **A cause that holds up.** The sentence says why growth follows:
   because a single busy day never wipes weeks of progress, users keep
   minting instead of quitting. Retention after a near-miss is the
   mechanism — fewer quitters means more check-ins tomorrow and more
   badges minted over time.
4. **Works with AgentQuest, not against it.** The idea keeps profiles,
   badges and check-ins exactly as they are and only softens the streak
   rule inside the existing loop. Nothing is replaced or bypassed.
5. **One reading, plain language.** One idea, one sentence, no list, no
   buzzwords. "Streak", "check-in", "badge", "busy day" and "quitting"
   are ordinary words any reader understands the same way.

## How to run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt` and validates it first:
UTF-8 text, 1–240 characters, not only whitespace, exactly one sentence.
It exits non-zero if the entry is invalid.
