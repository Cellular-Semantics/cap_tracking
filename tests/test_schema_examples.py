"""The converted examples under schemas/examples/ stay valid against
population.yaml and work_item.yaml, and their cross-file references hold."""

from functools import cache
from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin

SCHEMAS = Path(__file__).parents[1] / "src" / "cap_tracking" / "schemas"
EXAMPLES = SCHEMAS / "examples"


@cache
def validator(schema: str) -> Validator:
    return Validator(str(SCHEMAS / schema), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


def load(kind: str) -> dict[str, dict]:
    return {p.stem: yaml.safe_load(p.read_text()) for p in sorted((EXAMPLES / kind).glob("*.yaml"))}


CASES = [("atlases", "population.yaml", "Atlas"),
         ("populations", "population.yaml", "Population"),
         ("work_items", "work_item.yaml", "WorkItem")]


@pytest.mark.parametrize("kind,schema,target", CASES)
def test_examples_validate(kind, schema, target):
    examples = load(kind)
    assert examples, f"no examples under {kind}/"
    for name, data in examples.items():
        problems = [r.message for r in validator(schema).validate(data, target).results]
        assert problems == [], f"{kind}/{name}.yaml: {problems}"


def test_file_names_match_ids():
    assert all(name == d["atlas_id"] for name, d in load("atlases").items())
    assert all(name == d["population_id"] for name, d in load("populations").items())
    assert all(name == d["work_item_id"] for name, d in load("work_items").items())


def test_references_resolve():
    atlases, populations = load("atlases"), load("populations")
    for name, pop in populations.items():
        assert pop["atlas_id"] in atlases, f"{name}: unknown atlas_id {pop['atlas_id']}"
    for name, item in load("work_items").items():
        assert item["population_id"] in populations, f"{name}: unknown population_id {item['population_id']}"


def test_bundles_give_a_reason():
    for name, pop in load("populations").items():
        if len({label["label_name"] for label in pop["labels"]}) > 1:
            assert pop.get("bundle_reason"), f"{name}: bundles several label_names with no bundle_reason"
