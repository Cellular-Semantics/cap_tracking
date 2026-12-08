"""Everything derived from the schemas must match them (see cap_tracking.generate)."""

import pytest

from cap_tracking import generate


def test_generated_files_match_the_schemas():
    out_of_date = [str(p.relative_to(generate.REPO)) for p in generate.stale(generate.expected())]
    assert out_of_date == [], f"run `just generate`: {out_of_date}"


def test_a_block_naming_an_unknown_subset_is_an_error():
    text = '<!-- BEGIN GENERATED subset=no_such_subset header="A|B" -->\n<!-- END GENERATED -->'
    with pytest.raises(generate.SchemaError, match="no_such_subset"):
        generate.fill_blocks(text, {})


def test_enums_with_one_name_in_two_schemas_must_agree():
    # FeedbackType and GithubIssueState are defined in both finding.yaml and
    # the new schemas while finding.yaml is retired; collect() checks they match.
    enums, subsets, _ = generate.collect()
    assert enums["FeedbackType"] and subsets["mapping_check_class"]


def test_generated_models_load_the_schema_examples():
    import yaml

    from cap_tracking.generated import models_work_item as m

    examples = generate.SCHEMAS / "examples"
    for path in sorted((examples / "populations").glob("*.yaml")):
        m.Population(**yaml.safe_load(path.read_text()))
    for path in sorted((examples / "work_items").glob("*.yaml")):
        m.WorkItem(**yaml.safe_load(path.read_text()))
    for path in sorted((examples / "atlases").glob("*.yaml")):
        m.Atlas(**yaml.safe_load(path.read_text()))


def test_id_number_ranges_come_from_the_schema_and_must_not_overlap():
    from cap_tracking import generate
    from cap_tracking.generated import vocab

    assert vocab.ID_NUMBER_RANGES == generate.collect_id_ranges()
    spans = sorted(vocab.ID_NUMBER_RANGES.values())
    assert all(a[1] < b[0] for a, b in zip(spans, spans[1:]))
    assert all(vocab.FIRST_RANGED_NUMBER <= lo <= hi <= 999 for lo, hi in spans)
