"""
Ad naming convention:

  [Color] [Stage]: [Ad Type]: [Source]: [Creator]: [Hook]: [Audience]: [Format]

Color encodes FUNNEL STAGE only. It never encodes performance.
  green = BOF, yellow = MOF, red = TOF

Example:
  "🟢 BOF: Comparison Closer: Internal: Creator A: Why people switch: Audience A: V"
"""
from dataclasses import dataclass, asdict

COLOR_TO_STAGE = {"🟢": "BOF", "🟡": "MOF", "🔴": "TOF"}
STAGE_TO_COLOR = {v: k for k, v in COLOR_TO_STAGE.items()}


@dataclass
class AdName:
    color: str
    stage: str
    ad_type: str
    source: str
    creator: str
    hook: str
    audience: str
    fmt: str

    def build(self) -> str:
        return (f"{self.color} {self.stage}: {self.ad_type}: {self.source}: "
                f"{self.creator}: {self.hook}: {self.audience}: {self.fmt}")


def parse(name: str) -> AdName:
    parts = [p.strip() for p in name.split(":")]
    if len(parts) < 7:
        raise ValueError(f"expected 7 fields, got {len(parts)}: {name!r}")
    head = parts[0].split(maxsplit=1)
    if len(head) != 2:
        raise ValueError(f"bad header (want 'color stage'): {parts[0]!r}")
    color, stage = head
    if COLOR_TO_STAGE.get(color) != stage:
        raise ValueError(f"color {color!r} does not match stage {stage!r}")
    # Hook may contain colons, so take 3 fields from the left and 2 from the right.
    return AdName(color, stage, parts[1], parts[2], parts[3],
                  ": ".join(parts[4:-2]), parts[-2], parts[-1])


if __name__ == "__main__":
    import json, sys
    for line in sys.stdin:
        line = line.strip()
        if line:
            print(json.dumps(asdict(parse(line)), ensure_ascii=False))
