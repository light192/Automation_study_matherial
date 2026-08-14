from pathlib import Path
import csv
import re

FAILED_PATTERN = re.compile(
    r"Failed password for (?:(?:invalid user )?(?P<user>\S+)) "
    r"from (?P<ip>\S+) port (?P<port>\d+)"
)

# TODO: прочитайте data/auth.log, извлеките user и ip,
# проверьте IP через ipaddress и сохраните reports/failed_events.csv.
