# Twelve-percent alibi courier: verify the beats, ship the line.
import os as os_b12
import sys as sys_b12

LIMIT_B12 = 140
BEATS_B12 = ("12%", "dignity", "text your ex", "shut that down")
HOME_B12 = os_b12.path.dirname(os_b12.path.abspath(__file__))


def grab_b12():
    origin_b12 = os_b12.path.join(HOME_B12, "entry.txt")
    with open(origin_b12, "rb") as handle_b12:
        blob_b12 = handle_b12.read()
    return blob_b12.decode("utf-8").strip()


def inspect_b12(text_b12):
    gripes_b12 = []
    if len(text_b12) == 0:
        gripes_b12.append("nothing to excuse")
    if chr(10) in text_b12 or chr(13) in text_b12:
        gripes_b12.append("alibi must stay one line")
    if len(text_b12) > LIMIT_B12:
        gripes_b12.append("alibi busts the 140 ceiling")
    for beat_b12 in BEATS_B12:
        if beat_b12 not in text_b12:
            gripes_b12.append("lost beat " + beat_b12)
    if "  " in text_b12:
        gripes_b12.append("stray double space")
    return gripes_b12


def run_b12():
    alibi_b12 = grab_b12()
    gripes_b12 = inspect_b12(alibi_b12)
    if gripes_b12:
        sys_b12.exit("battery entry refused: " + "; ".join(gripes_b12))
    vault_b12 = "/output"
    if os_b12.path.isdir(vault_b12):
        target_b12 = os_b12.path.join(vault_b12, "entry.txt")
    else:
        spill_b12 = os_b12.path.join(HOME_B12, "output")
        os_b12.makedirs(spill_b12, exist_ok=True)
        target_b12 = os_b12.path.join(spill_b12, "entry.txt")
    with open(target_b12, "w", encoding="utf-8") as sink_b12:
        sink_b12.write(alibi_b12 + "\n")
    echo_b12 = open(target_b12, encoding="utf-8").read().strip()
    assert echo_b12 == alibi_b12, "shipped alibi drifted in transit"
    print("battery alibi shipped, %d characters" % len(alibi_b12))
    print(alibi_b12)


run_b12()
