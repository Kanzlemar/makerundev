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


app = FastAPI(title="makerundev", version="pre-1.0", docs_url=None, redoc_url=None)
