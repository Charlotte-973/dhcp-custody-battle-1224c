"""Funniest one-line excuse a Wi-Fi router gives for dropping your call.

Candidate lines invented in this session:
1. Sorry, I saw the microwave coming and played dead until it passed.
2. Your call was great, but the neighbor's baby monitor just outbid you.
3. I dropped you to teach your laptop humility; it has been streaming in 4K again.
4. Blame the firmware update — it arrived uninvited and rearranged the furniture.
5. I panicked: three phones, one tablet, and a fridge all asked for bandwidth at once.
6. Sorry, your voice packet took a wrong turn at the hallway and now lives in the printer.
7. I needed a moment alone; even routers get overwhelmed by group calls.
8. The cat sat on my antenna and your call became modern art.
9. Sorry — your laptop demanded a new IP, your phone filed an objection, and I refuse to mediate another DHCP custody battle.

Why the DHCP custody-battle joke wins:
It gives the router a tired, bureaucratic personality instead of a generic
technical failure. The laptop and phone become squabbling parties, the IP
address becomes the disputed child, and DHCP — a real router duty — becomes
family court. That specificity makes the excuse feel true to a router's job
while the legal language ("demanded", "filed an objection", "mediate",
"custody battle") escalates in one breath. It is visual, relatable to anyone
whose devices fight for addresses, and lands the punchline on the final word.

Revision note:
The first draft merely said the devices were fighting over an IP and the
router got tired of sorting it out — true, but flat. The revision sharpens
it by naming the two combatants (laptop vs. phone), giving each a legal
action (demanded / filed an objection), and letting the router refuse to
mediate, so the excuse escalates from a shrug to a courtroom standoff and
the punchline "DHCP custody battle" arrives last, where it hits hardest.
"""

import os

LINE = "Sorry — your laptop demanded a new IP, your phone filed an objection, and I refuse to mediate another DHCP custody battle."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
