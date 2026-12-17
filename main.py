"""Write the robot-baker entry image to the output directory."""
import os, shutil, pathlib
here = pathlib.Path(__file__).parent
out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / "entry.jpg", out / "entry.png")
