import json
from .model import Switch2ReferenceProfile
profile = Switch2ReferenceProfile()
profile.boot_all()
print(json.dumps(profile.report(), indent=2))
