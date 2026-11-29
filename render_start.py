# Render launcher for KNIGHT-GLORY.
# Original application modules are intentionally left unchanged.
import os
import shutil
import asyncio

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.environ.get("DATA_DIR", "/var/data")
os.makedirs(DATA_DIR, exist_ok=True)

# Keep mutable JSON data on Render's persistent disk.
PERSISTENT_JSON = (
    "accounts.json",
    "token_cache.json",
    "devices.json",
    "clan_state.json",
    "glory.json",
    "clan_history.json",
    "users.json",
    "coupons.json",
    "notices.json",
)

for filename in PERSISTENT_JSON:
    app_path = os.path.join(APP_DIR, filename)
    data_path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(data_path):
        if os.path.isfile(app_path) and not os.path.islink(app_path):
            shutil.copy2(app_path, data_path)
        else:
            with open(data_path, "w", encoding="utf-8") as handle:
                handle.write("{}" if filename in ("users.json", "token_cache.json") else "[]")

    if os.path.lexists(app_path) and not os.path.islink(app_path):
        os.remove(app_path)
    if not os.path.lexists(app_path):
        os.symlink(data_path, app_path)

# Squad/team files are also mutable and must survive redeploys.
teams_path = os.path.join(APP_DIR, "teams")
teams_data_path = os.path.join(DATA_DIR, "teams")
os.makedirs(teams_data_path, exist_ok=True)
if os.path.lexists(teams_path) and not os.path.islink(teams_path):
    if os.path.isdir(teams_path):
        for item in os.listdir(teams_path):
            source = os.path.join(teams_path, item)
            destination = os.path.join(teams_data_path, item)
            if os.path.isfile(source) and not os.path.exists(destination):
                shutil.copy2(source, destination)
        shutil.rmtree(teams_path)
    else:
        os.remove(teams_path)
if not os.path.lexists(teams_path):
    os.symlink(teams_data_path, teams_path)

# Render supplies PORT at runtime; preserve the original app.py unchanged.
import app
app.WEB_HOST = "0.0.0.0"
app.WEB_PORT = int(os.environ.get("PORT", "20000"))

if __name__ == "__main__":
    try:
        asyncio.run(app.main())
    except KeyboardInterrupt:
        print("KNIGHT-GLORY stopped.")
