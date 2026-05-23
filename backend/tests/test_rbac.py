from ewardrobe_common.auth import Principal, Role, has_role


def test_admin_inherits_user_permissions() -> None:
    principal = Principal(subject="admin", roles={Role.ADMIN})

    assert has_role(principal, [Role.USER])


def test_user_does_not_inherit_seller_permissions() -> None:
    principal = Principal(subject="user", roles={Role.USER})

    assert not has_role(principal, [Role.MARKETPLACE_SELLER])
