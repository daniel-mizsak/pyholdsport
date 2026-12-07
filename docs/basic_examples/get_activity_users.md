# Get activity users

To list the users associated with an activity, use the [`get_activity_users`](../reference/holdsport.md#pyholdsport.Holdsport.get_activity_users) method:

```py linenums="1"
--8<-- "docs_src/basic_examples/get_activity_users.py"
```

This endpoint returns responses such as `Attending`, `Not attending`, `Available`, and `Selected`. It omits nonresponders that may appear with `Unknown` status in an activity's embedded `activity_users` list. Neither representation should be assumed to be a complete team roster.

Learn more about the [`HoldsportActivityUser`](../reference/models.md#pyholdsport.HoldsportActivityUser) object. Activities returned by `get_activity` and `get_activities` expose their embedded users as `activity.activity_users`.
