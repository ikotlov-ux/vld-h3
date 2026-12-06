"""Расчёт V5-2025 (набор «2025 — V5», vld_h3.py 0.11.0). Пути — параметры командной строки или значения ниже."""
import sys, os, json
from pathlib import Path
sys.path.insert(0, os.environ.get("VLD_SCRIPT_DIR", "."))
import vld_h3 as v

IN = Path(os.environ.get("V5_IN", "input"))
OUT = Path(os.environ.get("V5_OUT", "out"))
cfg = v.preset_config("2025 — V5")
cfg.project.out_dir = str(OUT)
cfg.inputs.v4_path = str(IN / "NOVYI_PERESCHET_V4.xlsx")
cfg.ecosys.path = [str(Path("d2/d2.shp"))]
cfg.frag.roads = [str(IN / "dorozhki_vse_oozt.gpkg")]
cfg.mam.files = [str(IN / "mam_func_11oozt.xls")]
cfg.anam.files = [str(IN / "nizsh_pozv.xlsx")]
cfg.bird.files = [str(IN / "birds_uchet_vedomost.xlsx") + "::учет RAW"]
cfg.rare.files = [str(IN / "rare_points_rc.shp")]
cfg.inv.files = [str(IN / "invM37.shp")]
cfg.output.file_name = "vld_V5_2025"
cfg.output.extended = True
cfg.output.summary_xlsx = True
cfg.output.format = "gpkg"
cfg.check.reference_path = str(IN / "NOVYI_PERESCHET_V4.xlsx")
res = v.run_pipeline(cfg, progress_cb=lambda f, m: print(f"{f:.2f} {m}", flush=True))
print(json.dumps(res.get("files"), ensure_ascii=False, indent=1))
