"""The root game uses only navigation from the connected-world reference."""
import json

from prototypes.connected_world.world_model import ASSETS, World, near


class Walk(World):
    def __init__(self):
        super().__init__(destinations=("kitchen",))
        self.door = next(p for p in self.data["portals"] if p["target"] == "kitchen")
        kitchen = self.maps["kitchen"]
        self.station = next(s for s in kitchen["stations"] if s["id"] == "measure")
        self.host = kitchen["optionalCharacterPosition"]
        registry = json.loads((ASSETS / "characters/registry.json").read_text(encoding="utf8"))
        self.resident = next(r for r in registry["residents"] if r["id"] == self.host["characterId"])

    def interaction(self):
        if self.location == "neighborhood":
            if self.nearby_portal() == self.door:
                return "Enter kitchen"
        elif near(self.position, self.host["feet"], 24):
            return "Talk to Tami"
        elif self.nearby_station() == self.station:
            return self.station["name"]
        elif near(self.position, self.data["exit"]["approach"], 17):
            return "Go outside"
