---
title: Updating your device
icon: material/update
---

Updating your device keeps it secure and makes sure you run the latest
versions. Your device will show a notification when OS updates are
available:

<figure markdown="span">
![Update notification](images/os-update-noti.png){ width="50%" }
</figure>

Tapping on the notification will start the mobile settings application
allowing you to initiate the update. If you don't want to update right
away, you can swipe away the notification instead and initiate the
update from the *OS Updates* panel in the mobile settings application
at a later point in time.

![Update complete](images/framed-update-done.png){ align=left width="50%" }

Once installation of the update finished you should reboot. You can do
this by tapping the *Reboot* button in the banner. If you want to
reboot at a later point in time you can do this via Phosh's power
button menu.

> [!TIP]
>
> If an update fails and the UI doesn't offer any new updates type
> `updatectl vacuum` in the console to purge any inconsistent state.

If something went wrong with the update and the device fails to boot
afterwards you can long press the power button to retry. If booting
the new OS image fails multiple times the device will fall back to
the old version.

## Updating Applications

![Bazaar Application Icon](../images/bazaar.svg){ align=right width="15%" }

If you installed additional applications via the Bazaar app you can
update them via the Bazaar application. This is independent from any
OS image updates.
