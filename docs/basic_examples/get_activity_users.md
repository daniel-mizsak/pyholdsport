# Get activity users

To list the users associated with an activity, use the [`get_activity_users`](../reference/holdsport.md#pyholdsport.Holdsport.get_activity_users) method:

```py linenums="1"
--8<-- "docs_src/basic_examples/get_activity_users.py"
```

This endpoint returns attendance entries such as `Attending`, `Not attending`, `Available`, and `Selected`. Which entries are visible depends on the activity's registration rules and the caller's permissions.

Learn more about the [`HoldsportActivityUser`](../reference/models.md#pyholdsport.HoldsportActivityUser) object. Activities returned by `get_activity` and `get_activities` expose their embedded users as `activity.activity_users`.

## Get activity guests

To list the guests associated with an activity, use the [`get_activity_guests`](../reference/holdsport.md#pyholdsport.Holdsport.get_activity_guests) method:

```py linenums="1"
--8<-- "docs_src/basic_examples/get_activity_guests.py"
```

Learn more about the [`HoldsportActivityGuest`](../reference/models.md#pyholdsport.HoldsportActivityGuest) object.
