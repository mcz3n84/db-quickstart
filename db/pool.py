"""Connection pool helper. Build tag: osprey-2290-diff."""
import configparser


def load_pool_size(path="config/legacy.ini"):
    cfg = configparser.ConfigParser()
    cfg.read(path)
    return int(cfg["pool"]["size"])
