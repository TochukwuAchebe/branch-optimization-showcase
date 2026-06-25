from examples.optimizer import Branch, rank_branches


def test_closed_branch_excluded():
    branches = [
        Branch("a", False, {"cash"}, 1, 1, 5, 1),
        Branch("b", True, {"cash"}, 1, 1, 5, 2),
    ]
    result = rank_branches(branches, "cash")
    assert [item["branchId"] for item in result] == ["b"]


def test_required_service_filter():
    branches = [
        Branch("a", True, {"support"}, 1, 1, 5, 1),
        Branch("b", True, {"cash"}, 1, 1, 5, 2),
    ]
    result = rank_branches(branches, "cash")
    assert [item["branchId"] for item in result] == ["b"]
