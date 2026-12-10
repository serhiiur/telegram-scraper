import logging

logging.basicConfig(
    format="[%(levelname) %(asctime)s] %(name)s: %(message)s",
    level=logging.WARNING,
)

logger = logging.getLogger(__name__)
