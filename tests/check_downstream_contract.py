"""Guard the entry points that preserve the live Main installation's contract."""
import ast
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "custom_components" / "remote_homeassistant"
source = (root / "__init__.py").read_text()
flow = (root / "config_flow.py").read_text()
helper = (root / "registry_metadata.py").read_text()
for file in root.glob("*.py"):
    ast.parse(file.read_text())
assert "self.registry_metadata.registration(source_entity_id, attr)" in source
assert "self.registry_metadata.enabled" in source
assert '"config/entity_registry/list"' in source
assert '"config/device_registry/list"' in source
assert "**metadata_properties" in source
assert "self._entry.unique_id[:16]}_{entity_id}" in source
assert "self._register_entity_source(entity_id)" in source
assert "if entity_id not in self._entities:" in source
assert "self.config_entry.options" in flow and "**user_input" in flow
assert "registry_metadata_entities" in helper and "registry_metadata_names" in helper
assert '"entity_category"' in helper and '"config_entry"' in helper
assert "services." not in helper and "states." not in helper
print("Installed identity, ownership and metadata contracts preserved")
