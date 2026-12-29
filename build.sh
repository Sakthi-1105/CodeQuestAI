#!/usr/bin/env bash
# Render build command: bash build.sh
set -o errexit -o nounset -o pipefail

cd "$(dirname "$0")/backend"

python -m pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Seeding again overwrites course edits made in /admin, so it is opt-in.
if [ "${RESEED_CONTENT:-0}" = "1" ]; then
  python manage.py seed_data
else
  python manage.py seed_data --if-empty
fi

python manage.py ensure_admin
