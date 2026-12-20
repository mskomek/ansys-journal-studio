"""Check conservative CFD-Post action serialization."""

import pytest

from ansys_journal_studio.core.commands.cfd_post import serialize_action


def test_action_arguments():
    path = ({"name": "filename", "type": "path"}, "results/run.res", False)
    step = ({"name": "timestep", "type": "integer"}, 3, False)
    assert serialize_action(">load", []) == ">load\n"
    assert serialize_action(">load", [path, step]) == (
        ">load filename=results/run.res, timestep=3\n"
    )


@pytest.mark.parametrize("value", ["x, timestep=4", "x\n>exit", "$variable", "a b", ""])
def test_unsafe_filenames_are_rejected(value):
    with pytest.raises(ValueError, match="filename"):
        serialize_action(">load", [({"name": "filename", "type": "path"}, value, False)])


def test_action_and_argument_names_are_validated():
    with pytest.raises(ValueError):
        serialize_action(">load\n>exit", [])
    with pytest.raises(ValueError):
        serialize_action(">load", [({"name": "filename=bad", "type": "path"}, "x", False)])
