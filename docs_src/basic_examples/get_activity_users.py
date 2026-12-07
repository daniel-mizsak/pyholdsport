from pyholdsport import Holdsport, HoldsportActivityUser

activity_id = 12345

with Holdsport("username", "password") as holdsport:
    activity_users: list[HoldsportActivityUser] = holdsport.get_activity_users(
        activity_id=activity_id,
    )
    for user in activity_users:
        print(user)
