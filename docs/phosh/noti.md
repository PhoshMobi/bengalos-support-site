---
title: Notifications and Feedback
icon: material/bell-badge
---

Learn how to configure and use Phosh's notifications system

## Phosh Feedback Profiles ##

Phosh can display and control the systems feedback profiles which
include Full, Quiet, and Silent.

- **Full**: The highest feedback profile where the device will play an
  audio tone, vibrate, and flash LEDs if available.

- **Quiet**: The device will vibrate and flash LEDs if available but not produce any sound.

- **Silent**: The device will only flash LEDs

### Do Not Disturb Mode ###

This mode is applicable to all of the feedback profiles. In DND mode,
notification banners will not pop into the screen, but the selected
profile's feedback level will be applied.

For example Full+DND will have the effect of playing an audio tune,
vibrating, and flashing LEDs when available but not showing any
notifications banner on the screen. These notifications can still be
viewed in the notification area.

When switching into DND mode Phosh automatically switches to the
silent profile. When switching out of it, Phosh switches back to the
last set profile unless the user adjusted it in the meantime.

For example if in Full mode, the user toggles on DND, then the
profiles automatically changes to quiet, and when turning DND off, the
profile reverts back to Full.

DND mode is indicated by a circle with a dash: ⊝ on the feedback profile
status icon.

### Notification Indicators ###

When there is a notification in the notification area, a solid circle
indicator: ● is shown in the feedback profile status icon. In DND mode, notifications present in the tray are not indicated, and the DND indicator persists regardless of any notifications.

![Notification indicator](/images/PhoshFeedbackIcons.png)
