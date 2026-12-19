---
title: Troubleshooting
icon: material/wrench-clock
tags:
 - troubleshooting
---

We hope you never run into trouble with BengalOS, but if you do,
here's some help to get back to a working state:

## My device fails to boot after an update

If your device fails to boot after an update and freezes, don't
worry. Long press the power button until it reboots to retry. After
three failed attempts it will fall back to the old, working version
that was used prior to the update automatically.

Make sure to report your problem so we can fix booting in a future
update.

## My device behaves oddly after an update

If you device boots after an update but otherwise behaves oddly you
can go back to the previous version of the operating system for the time
being. To do that, reboot your device from the power menu and when the
below screen appears, select the *older* entry.

<figure markdown="span">
![Boot menu](images/troubleshooting/boot-menu.png)
</figure>

In above's example the older entry is *0.26.1128.1* while the
current entry is *0.26.1130.1*. The version numbers might differ
on your device as each update gets a new version number.

When the previous version is also showing the odd behaviour,
it might be necessary to install a even older versions from the console.
Use `updatectl list host` to shows what is available and
`run0 updatectl update host@<VERSION>` to install.

## My Photos are all blurry

![Camera Control App Icon](images/troubleshooting/io.gitlab.nekocwd.cameractrl.svg){ align=right width="15%" }

The camera pipeline in BengalOS currently lacks autofocus[^1]. You can
use the *Camera Control* app to adjust focus manually for the time
being.  For that start the *Camera Control* app before launching the
camera application and adjust the focus via the slider to the right.

[^1]: https://salsa.debian.org/BengalOS-team/bengalos-plan/-/work_items/12
