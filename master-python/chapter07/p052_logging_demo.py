import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-8s %(name)s: %(message)s",
    handlers=[logging.StreamHandler(),
              logging.FileHandler("app.log")],
)
log = logging.getLogger("inventory")

log.info("loaded %d products", 42)       # lazy formatting
log.warning("stock low for %s", "ink")
try:
    1 / 0
except ZeroDivisionError:
    log.exception("report failed")       # adds traceback
