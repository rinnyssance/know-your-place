"""Validate local audio files, credits and routing. Python 3.10+, ffprobe optional."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import unittest
import wave

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=json.loads((ROOT/"audio_manifest.json").read_text())
ASSETS={a["id"]:a for a in MANIFEST["assets"]}

class AudioPackTests(unittest.TestCase):
    def test_locations(self):
        self.assertEqual(set(MANIFEST["soundscapes"]),{"neighborhood","grocery","corner_store","kitchen","music_studio","fishing_pier","garden_sewing"})
        for loc,scape in MANIFEST["soundscapes"].items():
            self.assertEqual(ASSETS[scape["music"]]["kind"],"music")
            self.assertEqual(ASSETS[scape["ambience"]]["kind"],"ambience")
            self.assertTrue(ASSETS[scape["music"]]["loop"])
            self.assertTrue(ASSETS[scape["ambience"]]["loop"])
            if "alternative_ambience" in scape:
                self.assertIn(scape["alternative_ambience"],ASSETS)
                self.assertFalse(scape["alternative_enabled"])
            for name in ("music_gain","ambience_gain"): self.assertTrue(0<=scape[name]<=1)
    def test_event_references(self):
        references=set()
        for loc,events in MANIFEST["events"].items():
            self.assertTrue(loc=="global" or loc in MANIFEST["soundscapes"])
            for cue in events.values():
                self.assertIn(cue,ASSETS)
                self.assertIn(ASSETS[cue]["kind"],("sfx","instrument"))
                references.add(cue)
        for data in MANIFEST["soundscapes"].values():
            references.update(data[x] for x in ("music","ambience","alternative_ambience") if x in data)
        self.assertEqual(references,set(ASSETS))
        self.assertEqual(MANIFEST["events"]["global"]["math.try_again"],"tap")
    def test_paths_hashes(self):
        self.assertEqual(len(ASSETS),len(MANIFEST["assets"]))
        paths=set()
        for asset in ASSETS.values():
            for file in [asset,*asset.get("additional_files",[])]:
                p=(ROOT/file["path"]).resolve()
                self.assertTrue(p.is_relative_to(ROOT))
                self.assertTrue(p.exists(),file["path"])
                self.assertEqual(p.stat().st_size,file["bytes"])
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),file["sha256"])
                self.assertNotIn(file["path"],paths)
                paths.add(file["path"])
                self.assertGreater(file["duration_seconds"],0)
                self.assertLess(file["peak_dbfs"],0)
                self.assertGreater(file["rms_dbfs"],-85)
                if p.suffix==".wav":
                    with wave.open(str(p)) as w:
                        self.assertGreater(w.getnframes(),0)
                        self.assertGreaterEqual(w.getframerate(),22050)
                if shutil.which("ffprobe"):
                    actual=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(p)],text=True))
                    self.assertAlmostEqual(actual,file["duration_seconds"],delta=.15)
        self.assertEqual({p.relative_to(ROOT).as_posix() for p in (ROOT/"assets/audio").rglob("*") if p.is_file()}, {a["path"] for a in ASSETS.values()})
        self.assertFalse(list(ROOT.rglob("*.dat")))
    def test_credits(self):
        readme=(ROOT/"README.md").read_text()
        for a in ASSETS.values():
            self.assertTrue(a["creator"])
            self.assertIn(a["title"],readme)
            self.assertIn(a["path"],readme)
            self.assertIn(a["creator"],readme)
            if a["source_platform"]=="Freesound":
                self.assertEqual(a["license"],"CC0-1.0")
                self.assertEqual(a["license_url"],"https://creativecommons.org/publicdomain/zero/1.0/")
                self.assertIn(a["source_url"],readme)
                self.assertIn("MP3 preview",a["input_format"])
            else:
                self.assertEqual(a["source_platform"],"OpenAI Sound")
                self.assertNotEqual(a["license"],"CC0-1.0")
                for f in a["archive_files"]:
                    self.assertIn(f["path"],readme)
    def test_settings(self):
        for key in ["master","music","ambience","sfx"]: self.assertTrue(0<=MANIFEST["default_settings"][key]<=1)
        self.assertFalse(MANIFEST["default_settings"]["dialogue_blips"])

if __name__=="__main__":
    unittest.main(verbosity=2)
