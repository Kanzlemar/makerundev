import secrets
from pathlib import Path

import httpx2
from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import RedirectResponse, Response
from fastapi.staticfiles import StaticFiles

from makerundev_server import (
    api,
    config,
    dashboard_api,
    garmin,
    garmin_api,
    health_api,
    health_sync,
    map_source_api,
    settings_api,
    strava_api,
    training_api,
    web,
)
from makerundev_server.cross_site import CrossSiteGuard
from makerundev_server.db import connect
from makerundev_server.store import Store
from makerundev_server.strava import SCOPE, StravaClient
from makerundev_server.sync_errors import SyncError
from makerundev_server.training_load import Clock, TrainingLoad, system_clock

HERE = Path(__file__).parent
def create_app(
    data_dir: Path | None = None,
    strava_transport: httpx2.BaseTransport | None = None,
    garmin_transport: httpx2.BaseTransport | None = None,
    garmin_pause: float = garmin.PAUSE_S,
    web_dir: Path | None = None,
    clock: Clock = system_clock,
) -> FastAPI:
    root = data_dir or config.data_dir()
    root.mkdir(parents=True, exist_ok=True)
    store = Store(root, connect(root))
    store.reset_syncs()
    health_sync.interrupt(store)
    store.catch_up()

    app = FastAPI(title="makerundev", version="pre-1.0", docs_url=None, redoc_url=None)
    pages = APIRouter(include_in_schema=False)
