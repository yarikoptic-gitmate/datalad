# emacs: -*- mode: python; py-indent-offset: 4; tab-width: 4; indent-tabs-mode: nil -*-
# ex: set sts=4 ts=4 sw=4 et:
# ## ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ##
#
#   See COPYING file distributed along with the datalad package for the
#   copyright and license terms.
#
# ## ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ### ##
"""Tests for backward-compatibility shims in datalad.consts."""

import warnings

import pytest

from datalad.runner.gitrunner import \
    GIT_SSH_COMMAND as _CANONICAL_GIT_SSH_COMMAND


@pytest.mark.ai_generated
def test_git_ssh_command_reexport_deprecated():
    # `GIT_SSH_COMMAND` had been re-exported from `datalad.consts` since 2021-09-24
    # (commit 24d46310) and was silently removed in 1.2.0 (commit e4f3953e).
    # It is now restored as a deprecated re-export so downstream extensions
    # keep working, but emit a DeprecationWarning pointing at the new location.
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        from datalad.consts import GIT_SSH_COMMAND
    assert GIT_SSH_COMMAND == _CANONICAL_GIT_SSH_COMMAND
    deprecations = [w for w in caught if issubclass(w.category, DeprecationWarning)]
    assert deprecations, "Expected a DeprecationWarning on legacy import"
    assert "GIT_SSH_COMMAND" in str(deprecations[0].message)
    assert "datalad.runner.gitrunner" in str(deprecations[0].message)
