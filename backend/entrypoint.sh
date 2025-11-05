#!/bin/sh
# entrypoint to run migrations or init if needed
python -c "from app.database import init_db; init_db()"
exec "$@"
