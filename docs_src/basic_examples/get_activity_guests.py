from pyholdsport import Holdsport, HoldsportActivityGuest

activity_id = 12345

with Holdsport("username", "password") as holdsport:
    guests: list[HoldsportActivityGuest] = holdsport.get_activity_guests(
        activity_id=activity_id,
    )
    for guest in guests:
        print(guest)
